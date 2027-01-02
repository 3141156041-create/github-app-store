# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Auto-translate online (non-pinned) app names/descriptions to UI language.

Pinned apps ship hand-written names and descriptions in all 10 languages;
apps found online (charts / search / any owner/repo) only carry the author's
original repo name and description, so both are machine-translated on the
fly: free endpoints, batched (names and descriptions share each request),
cached in memory, and any failure silently falls back to the original text —
the store never breaks because translation is unavailable. The original
``owner/repo`` identifier is always kept alongside the translated name so a
download can still be identified exactly.
"""
import concurrent.futures
import json
import re
import urllib.parse
import urllib.request

# UI language -> translation target code
TARGETS = {"zh-CN": "zh-CN", "en": "en", "ja": "ja", "ko": "ko",
           "es": "es", "fr": "fr", "de": "de", "pt": "pt",
           "ru": "ru", "ar": "ar"}
_CACHE = {}
_CJK = re.compile(r"[一-鿿]")
_KANA = re.compile(r"[぀-ヿ]")
_HANGUL = re.compile(r"[가-힯]")
_CYRILLIC = re.compile(r"[Ѐ-ӿ]")
_ARABIC = re.compile(r"[؀-ۿ]")


def _already_in(text, lang):
    """Cheap script check: skip translating text already in the target."""
    if lang == "en":
        return all(ord(c) < 128 for c in text)
    if lang == "zh-CN":
        return bool(_CJK.search(text)) and not _KANA.search(text)
    if lang == "ja":
        return bool(_KANA.search(text))
    if lang == "ko":
        return bool(_HANGUL.search(text))
    if lang == "ru":
        return bool(_CYRILLIC.search(text))
    if lang == "ar":
        return bool(_ARABIC.search(text))
    return False


def _fetch(url, opener=None, timeout=6):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with (opener or urllib.request.urlopen)(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def _google(texts, target, opener=None):
    """Batch translate via the free gtx endpoint; newline-joined in/out."""
    joined = "\n".join(t.replace("\n", " ") for t in texts)
    url = ("https://translate.googleapis.com/translate_a/single?"
           + urllib.parse.urlencode({"client": "gtx", "sl": "auto",
                                     "tl": target, "dt": "t", "q": joined}))
    data = json.loads(_fetch(url, opener))
    out = "".join(seg[0] for seg in data[0] if seg and seg[0])
    lines = out.split("\n")
    if len(lines) != len(texts):
        raise ValueError("batch line mismatch")
    return [line.strip() or orig for line, orig in zip(lines, texts)]


def _clients5(texts, target, opener=None):
    """Batch translate via clients5 (dict-chrome-ex); repeated q params.

    translate.googleapis.com is unreachable from mainland China and a
    hanging request there left the whole chart untranslated on a real
    machine, so this endpoint is raced against it with hard timeouts.
    """
    qs = "&".join("q=" + urllib.parse.quote(t.replace("\n", " "))
                  for t in texts)
    url = ("https://clients5.google.com/translate_a/t?"
           "client=dict-chrome-ex&sl=auto&tl="
           + urllib.parse.quote(target) + "&" + qs)
    data = json.loads(_fetch(url, opener))
    if data and isinstance(data[0], str):
        data = [data]
    if not isinstance(data, list) or len(data) != len(texts):
        raise ValueError("batch mismatch")
    return [(x[0].strip() if x and x[0] and x[0].strip() else orig)
            for x, orig in zip(data, texts)]


def _batch(texts, target, opener=None):
    """Race the batch endpoints; first success wins, none may hang."""
    pool = concurrent.futures.ThreadPoolExecutor(max_workers=2)
    futures = [pool.submit(fn, texts, target, opener)
               for fn in (_clients5, _google)]
    try:
        for fut in concurrent.futures.as_completed(futures, timeout=8):
            try:
                return fut.result()
            except Exception:
                continue
    except Exception:
        pass
    finally:
        pool.shutdown(wait=False)
    raise ValueError("all batch endpoints failed")


def _mymemory(text, target, opener=None):
    url = ("https://api.mymemory.translated.net/get?"
           + urllib.parse.urlencode({"q": text[:450],
                                     "langpair": "autodetect|" + target}))
    data = json.loads(_fetch(url, opener))
    out = (data.get("responseData") or {}).get("translatedText") or ""
    if not out or "INVALID" in out or "QUERY LENGTH" in out \
            or "MYMEMORY WARNING" in out:
        raise ValueError("mymemory failed")
    return out


def translate_texts(texts, lang="zh-CN", opener=None):
    """Translate a list of descriptions into ``lang`` (same order/length).

    Empty / already-in-target / cached entries cost no request. Remaining
    texts go in chunks; on any endpoint failure the original is kept.
    """
    target = TARGETS.get(lang)
    result = list(texts)
    if not target:
        return result
    todo = []
    for i, text in enumerate(texts):
        text = (text or "").strip()
        if not text or _already_in(text, lang):
            continue
        key = (target, text)
        if key in _CACHE:
            result[i] = _CACHE[key]
        else:
            todo.append((i, text))
    # Group by script first: comments arrive in many languages at once
    # and the endpoint auto-detects one source language per request, so
    # mixing e.g. Japanese and Arabic in one batch mistranslates.
    def script_of(text):
        for name, rx in (("kana", _KANA), ("hangul", _HANGUL),
                         ("cyrillic", _CYRILLIC), ("arabic", _ARABIC),
                         ("cjk", _CJK)):
            if rx.search(text):
                return name
        return "latin"
    todo.sort(key=lambda item: script_of(item[1]))
    # chunk by count and total length so one request stays well-formed;
    # never let a chunk span two scripts
    chunks, chunk, size = [], [], 0
    for item in todo:
        if chunk and (len(chunk) >= 15 or size + len(item[1]) > 3500
                      or script_of(chunk[0][1]) != script_of(item[1])):
            chunks.append(chunk)
            chunk, size = [], 0
        chunk.append(item)
        size += len(item[1])
    if chunk:
        chunks.append(chunk)
    for chunk in chunks:
        originals = [t for _i, t in chunk]
        try:
            translated = _batch(originals, target, opener)
        except Exception:
            # fallback endpoint, in parallel (sequential per-text calls
            # took minutes when the batch endpoints were unreachable)
            def one(text):
                try:
                    return _mymemory(text, target, opener)
                except Exception:
                    return text
            with concurrent.futures.ThreadPoolExecutor(
                    max_workers=min(8, len(originals))) as pool:
                translated = list(pool.map(one, originals))
        for (i, text), out in zip(chunk, translated):
            result[i] = out
            if out != text:  # never cache failures as the original
                _CACHE[(target, text)] = out
    return result


def translate_text(text, lang="zh-CN", opener=None):
    if not (text or "").strip():
        return text
    return translate_texts([text], lang, opener)[0]


def repo_display_name(repo):
    """Readable app name from a repo dict / ``owner/repo`` / bare name.

    ``obsproject/obs-studio`` -> ``OBS Studio``,
    ``freeCodeCamp/freeCodeCamp`` -> ``Free Code Camp``. This humanised
    form is what gets translated; the raw identifier stays untouched.
    """
    if isinstance(repo, dict):
        raw = repo.get("name") or (repo.get("full_name") or "").split("/")[-1]
    else:
        raw = str(repo or "").split("/")[-1]
    raw = raw.strip()
    if not raw or any(ord(c) > 127 for c in raw):
        return raw
    spaced = re.sub(r"[-_.]+", " ", raw)
    spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", spaced)
    spaced = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", spaced)
    acronyms = {"ai", "api", "cli", "cpu", "css", "gpu", "gui", "html",
                "ide", "json", "obs", "pdf", "sdk", "sql", "ui", "url",
                "usb", "vpn", "xml"}
    words = []
    for word in spaced.split():
        if word.lower() in acronyms or re.fullmatch(
                r"[bcdfghjklmnpqrstvwxyz]{2,4}", word, re.I):
            words.append(word.upper())
        elif word.isupper() or any(c.isdigit() for c in word):
            words.append(word)
        else:
            words.append(word[:1].upper() + word[1:])
    return " ".join(words) or raw


def translate_repo_names(repos, lang="zh-CN", opener=None):
    """Translated display names for online repos, same order/length."""
    return translate_texts([repo_display_name(r) for r in repos],
                           lang, opener)


def translate_repo_names_and_descriptions(repos, lang="zh-CN", opener=None):
    """(translated names, translated descriptions) in shared requests."""
    repos = list(repos)
    texts = [repo_display_name(r) for r in repos]
    texts += [(r.get("description") or "") if isinstance(r, dict) else ""
              for r in repos]
    out = translate_texts(texts, lang, opener)
    return out[:len(repos)], out[len(repos):]
