# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Download safety audit: score a GitHub repo before downloading it.

Honest scope: this is a public-signal review (license, popularity,
maintenance, repo age, release assets + checksum files, archived /
disabled / suspicious-keyword flags), NOT antivirus scanning and NOT a
guarantee. It answers "does this look safe to download?" with a 0-100
score, a verdict (safe / caution / risky) and the checklist behind it,
so the user can decide. Risky downloads need an explicit override.
"""
import datetime
import re

OUR_OWNER = "3141156041-create"

# name/description/topics red flags: piracy / cheating tooling
_SUSPICIOUS = re.compile(
    r"\b(crack(ed|er)?|keygen|serial[\s_-]?key|warez|nulled|"
    r"license[\s_-]?bypass|activation[\s_-]?bypass|aimbot|wallhack|"
    r"game[\s_-]?cheat|stealer|rat[\s_-]?tool|phishing[\s_-]?kit)\b", re.I)
_RISKY_EXT = (".scr", ".bat", ".cmd", ".ps1", ".vbs", ".js", ".jse",
              ".wsf", ".hta", ".jar", ".com", ".pif")
_CHECKSUM = re.compile(r"sha256|sha512|checksum|\.sig$|\.asc$|sbom", re.I)


def _days_since(iso, today=None):
    if not iso:
        return None
    try:
        d = datetime.date.fromisoformat(str(iso)[:10])
    except ValueError:
        return None
    return ((today or datetime.date.today()) - d).days


def _check(key, ok, points, maximum, detail=""):
    return {"key": key, "ok": ok, "points": points,
            "max": maximum, "detail": detail}


def score_repo(repo, release=None, pinned=False, today=None, partial=False):
    """Score one repo dict (GitHub API shape) + optional latest release.

    Returns {score, level, can_download, blocked, checks:[...]}.
    level: "safe" >=70, "caution" 45-69, "risky" <45 or blocked.
    """
    repo = repo or {}
    checks = []
    blocked = bool(repo.get("archived") or repo.get("disabled"))

    # publisher trust / popularity (25)
    stars = int(repo.get("stargazers_count") or 0)
    owner = ((repo.get("owner") or {}).get("login") or "").lower()
    if pinned or owner == OUR_OWNER:
        checks.append(_check("publisher", True, 25, 25, "ours"))
    elif stars >= 10000:
        checks.append(_check("popularity", True, 25, 25, str(stars)))
    elif stars >= 1000:
        checks.append(_check("popularity", True, 21, 25, str(stars)))
    elif stars >= 100:
        checks.append(_check("popularity", True, 16, 25, str(stars)))
    elif stars >= 10:
        checks.append(_check("popularity", None, 8, 25, str(stars)))
    elif stars >= 1:
        checks.append(_check("popularity", None, 5, 25, str(stars)))
    else:
        checks.append(_check("popularity", False, 0, 25, "0"))

    # license (15): open, identifiable terms
    lic = ((repo.get("license") or {}).get("spdx_id") or "")
    if lic and lic != "NOASSERTION":
        checks.append(_check("license", True, 15, 15, lic))
    elif pinned:
        checks.append(_check("license", True, 15, 15, "MIT"))
    else:
        checks.append(_check("license", False, 0, 15, lic or "none"))

    # maintenance recency (15)
    pushed = _days_since(repo.get("pushed_at") or repo.get("updated_at"),
                         today)
    if pinned and pushed is None:
        checks.append(_check("maintenance", True, 15, 15, "ours"))
    elif pushed is None:
        checks.append(_check("maintenance", None, 4, 15, "unknown"))
    elif pushed <= 90:
        checks.append(_check("maintenance", True, 15, 15, f"{pushed}d"))
    elif pushed <= 365:
        checks.append(_check("maintenance", True, 11, 15, f"{pushed}d"))
    elif pushed <= 730:
        checks.append(_check("maintenance", None, 6, 15, f"{pushed}d"))
    else:
        checks.append(_check("maintenance", False, 0, 15, f"{pushed}d"))

    # repo age (10): brand-new repos are the classic malware vector
    age = _days_since(repo.get("created_at"), today)
    if pinned and age is None:
        checks.append(_check("age", True, 8, 10, "ours"))
    elif age is None:
        checks.append(_check("age", None, 3, 10, "unknown"))
    elif age >= 730:
        checks.append(_check("age", True, 10, 10, f"{age}d"))
    elif age >= 365:
        checks.append(_check("age", True, 8, 10, f"{age}d"))
    elif age >= 90:
        checks.append(_check("age", None, 4, 10, f"{age}d"))
    elif age >= 30:
        checks.append(_check("age", None, 2, 10, f"{age}d"))
    else:
        checks.append(_check("age", False, 0, 10, f"{age}d"))

    # release + checksum (25); partial = list view, release not fetched yet
    if partial:
        checks.append(_check("releasePending", None, 0, 0, "pending"))
        assets = []
    else:
        assets = (release or {}).get("assets") or []
    binaries = [a for a in assets
                if not _CHECKSUM.search(a.get("name") or "")]
    checksums = [a for a in assets if _CHECKSUM.search(a.get("name") or "")]
    if partial:
        pass
    elif release and binaries:
        checks.append(_check("release", True, 15, 15,
                             str(release.get("tag_name") or "")))
        if checksums:
            checks.append(_check("checksum", True, 10, 10,
                                 checksums[0].get("name") or ""))
        else:
            checks.append(_check("checksum", False, 0, 10, "none"))
    elif pinned:
        # our apps ship releases with .sha256; update check may not have
        # run yet, so credit the known packaging, marked as ours
        checks.append(_check("release", True, 15, 15, "ours"))
        checks.append(_check("checksum", True, 10, 10, "ours"))
    elif release:
        checks.append(_check("release", None, 6, 15, "no-binary"))
        checks.append(_check("checksum", False, 0, 10, "none"))
    else:
        checks.append(_check("release", False, 0, 15, "none"))
        checks.append(_check("checksum", False, 0, 10, "none"))

    # transparency (10): description + not a bare fork
    desc = (repo.get("description") or "").strip()
    if desc or pinned:
        checks.append(_check("description", True, 6, 6, ""))
    else:
        checks.append(_check("description", False, 0, 6, "none"))
    if repo.get("fork"):
        checks.append(_check("original", None, 1, 4, "fork"))
    else:
        checks.append(_check("original", True, 4, 4, ""))

    score = sum(c["points"] for c in checks)
    if not pinned:
        by_key = {c["key"]: c for c in checks}
        if not by_key["license"]["ok"]:
            score = min(score, 69)   # no license: caution at best
        if not partial and not by_key["release"]["ok"]:
            score = min(score, 69)   # no release package: caution at best

    # hard flags override the arithmetic
    haystack = " ".join([str(repo.get("full_name") or ""),
                         str(repo.get("name") or ""), desc,
                         " ".join(repo.get("topics") or [])])
    suspicious = bool(_SUSPICIOUS.search(haystack)) and not pinned
    risky_asset = any((a.get("name") or "").lower().endswith(_RISKY_EXT)
                      or re.search(r"\.[a-z0-9]{2,4}\.(exe|msi|dmg|pkg)$",
                                   (a.get("name") or "").lower())
                      for a in binaries)
    if suspicious:
        checks.append(_check("suspicious", False, 0, 0, "keyword"))
        score = min(score, 30)
        blocked = True
    if risky_asset and not pinned:
        checks.append(_check("riskyAsset", False, 0, 0, "script-ext"))
        score = min(score, 44)
    if repo.get("archived"):
        checks.append(_check("archived", False, 0, 0, "archived"))
        score = min(score, 30)
    if repo.get("disabled"):
        checks.append(_check("archived", False, 0, 0, "disabled"))
        score = min(score, 10)

    if partial:
        # scale repo-only signals (max 75) to 0-100 for list badges;
        # full audit at detail/download time re-scores with the release
        score = round(score * 100 / 75)
        if suspicious or repo.get("archived") or repo.get("disabled"):
            score = min(score, 30)
    score = max(0, min(100, score))
    level = "safe" if score >= 70 else "caution" if score >= 45 else "risky"
    if blocked:
        level = "risky"
    return {"score": score, "level": level, "blocked": blocked,
            "can_download": level != "risky", "checks": checks}


def audit_repo(full_name, opener=None, pinned=False, today=None):
    """Fetch repo + latest release from GitHub and score them.

    Network failure raises; callers decide how to present it (never
    silently call an unaudited download safe).
    """
    from .cli import github_get_json, API
    repo = github_get_json(f"{API}/repos/{full_name}", opener)
    release = None
    try:
        release = github_get_json(
            f"{API}/repos/{full_name}/releases/latest", opener)
    except Exception:
        release = None
    result = score_repo(repo, release, pinned=pinned, today=today)
    result["repo"] = repo.get("full_name") or full_name
    result["tag"] = (release or {}).get("tag_name") or ""
    return result


LABELS = {
    "zh-CN": {"safe": "安全 · 可以下载", "caution": "谨慎 · 核对后再下载",
              "risky": "高风险 · 不建议下载", "score": "安全评分",
              "note": "基于公开信号审核（许可证/热度/维护/发布包校验），不是杀毒保证。",
              "publisher": "自研软件，发布者可信", "popularity": "社区热度（星数）",
              "license": "开源许可证", "maintenance": "近期维护",
              "age": "仓库年龄", "release": "正式发布包",
              "checksum": "校验文件（SHA256/签名）", "description": "有项目说明",
              "original": "原创仓库（非 Fork）", "suspicious": "命中可疑关键词",
              "riskyAsset": "安装包是脚本类文件", "archived": "仓库已归档/停用", "releasePending": "发布包待详情页核查"},
    "en": {"safe": "Safe · OK to download",
           "caution": "Caution · verify before downloading",
           "risky": "Risky · download not recommended", "score": "Safety score",
           "note": "Public-signal review (license/popularity/maintenance/release checksums), not an antivirus guarantee.",
           "publisher": "Our own app, trusted publisher",
           "popularity": "Community popularity (stars)",
           "license": "Open-source license", "maintenance": "Recently maintained",
           "age": "Repository age", "release": "Official release package",
           "checksum": "Checksum file (SHA256/signature)",
           "description": "Has a project description",
           "original": "Original repo (not a fork)",
           "suspicious": "Suspicious keywords found",
           "riskyAsset": "Package is a script-type file",
           "archived": "Repository archived/disabled",
           "releasePending": "Release package checked on detail page"},
}


def label(key, lang="zh-CN"):
    table = LABELS.get(lang) or LABELS["en"]
    return table.get(key) or LABELS["en"].get(key) or key
