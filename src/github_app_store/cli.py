# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Local GitHub Software Store: our pinned 16 + search all of GitHub.

list / charts / search / show / code / download / serve / open. Zero dependencies.
Optional GITHUB_TOKEN env var raises the GitHub API rate limit.
"""
import argparse, base64, datetime, json, os, platform, re, sys, urllib.parse, urllib.request, webbrowser
from pathlib import Path
from .catalog_data import CATALOG
from .translate import (repo_display_name,
                        translate_repo_names_and_descriptions)

LANGS = CATALOG["langs"]
ALIASES = {"zh": "zh-CN", "cn": "zh-CN", "jp": "ja", "kr": "ko", "pt-br": "pt"}
API = "https://api.github.com"

def normalize_lang(v):
    if not v: return "zh-CN"
    v = v.replace("_", "-").split(".")[0]
    if v in LANGS: return v
    low = v.lower()
    if low in ALIASES: return ALIASES[low]
    for l in LANGS:
        if l.lower().startswith(low.split("-")[0]): return l
    return "en"

def ui(lang): return CATALOG["ui"].get(lang, CATALOG["ui"]["en"])
def apps(): return CATALOG["apps"]
def find(app_id):
    for a in apps():
        if a["id"] == app_id: return a
    return None
def tagline(a, lang):
    i = LANGS.index(lang) if lang in LANGS else 1
    return a["tag"][i] if i < len(a["tag"]) else a["tag"][1]
def app_name(a, lang="zh-CN"):
    """Display name in the chosen language (falls back to Chinese, then id)."""
    names = a.get("name") or []
    i = LANGS.index(lang) if lang in LANGS else 0
    return names[i] if i < len(names) and names[i] else (names[0] if names else a["id"])
def app_desc(a, lang="zh-CN"):
    """Description in the chosen language (desc[10], falls back to English)."""
    desc = a.get("desc") or []
    i = LANGS.index(lang) if lang in LANGS else 1
    if i < len(desc) and desc[i]: return desc[i]
    if len(desc) > 1 and desc[1]: return desc[1]
    return a.get("desc_zh") if lang == "zh-CN" else a.get("desc_en", "")
def app_feat(a, lang="zh-CN"):
    """Feature list in the chosen language (feat[10][3], falls back to English)."""
    feat = a.get("feat") or []
    i = LANGS.index(lang) if lang in LANGS else 1
    if i < len(feat) and feat[i]: return feat[i]
    if len(feat) > 1 and feat[1]: return feat[1]
    return a.get("feat_zh") if lang == "zh-CN" else a.get("feat_en", [])
def detect_os():
    s = platform.system().lower()
    return "windows" if s.startswith("win") else "macos" if s == "darwin" else "linux"

# ---- any GitHub repo (pinned id or owner/repo) ----
def resolve_app(name):
    """Pinned app by id, or any 'owner/repo' on GitHub. None if neither."""
    a = find(name)
    if a: return a
    if re.fullmatch(r"[\w.-]+/[\w.-]+", name or ""):
        return {"id": name, "repo": f"https://github.com/{name}",
                "releases": f"https://github.com/{name}/releases",
                "zip": f"{API}/repos/{name}/zipball",
                "api": f"{API}/repos/{name}"}
    return None

def github_get_json(url, opener=None):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "github-app-store"}
    token = os.environ.get("GITHUB_TOKEN")
    if token: headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with (opener or urllib.request.urlopen)(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

# ---- charts + search (all of GitHub) ----
def chart_query(chart_id, today=None):
    for c in CATALOG.get("charts", []):
        if c["id"] == chart_id:
            since = (today or datetime.date.today()) - datetime.timedelta(days=30)
            return c["query"].replace("{since30}", since.isoformat())
    return None

def search_url(query, sort="stars", limit=20, page=1):
    params = {"q": query, "per_page": max(1, min(limit, 100)), "page": page}
    if sort: params.update(sort=sort, order="desc")
    return API + "/search/repositories?" + urllib.parse.urlencode(params)

def search_repositories(query, sort="stars", limit=20, page=1, opener=None):
    """Return (total_count, [repo dicts]) from the GitHub Search API."""
    data = github_get_json(search_url(query, sort, limit, page), opener)
    return data.get("total_count", 0), data.get("items", [])

def print_repo(r, rank=None, desc=None, name=None):
    lic = (r.get("license") or {}).get("spdx_id") or ""
    meta = " · ".join(x for x in [f"★{r.get('stargazers_count',0)}",
                                   f"⑂{r.get('forks_count',0)}",
                                   r.get("language") or "", lic] if x)
    from .safety import score_repo, label
    audit = score_repo(r, partial=True)
    shown = name or repo_display_name(r)
    ident = "" if shown == r["full_name"] else f" ({r['full_name']})"
    print(f"{str(rank)+'. ' if rank else ''}{shown}{ident}  {meta}  "
          f"🛡{audit['score']} {label(audit['level'])}")
    if desc or r.get("description"): print("   ", desc or r["description"])
    print("   ", r["html_url"], "· download:", r["html_url"] + "/releases")

# ---- releases / download ----
def latest_assets(a, opener=None):
    """Return (tag, [{name,url,size}]) from GitHub API, or (None, [])."""
    try:
        data = github_get_json(a["api"] + "/releases/latest", opener)
    except Exception:
        return None, []
    return data.get("tag_name"), [{"name": x["name"], "url": x["browser_download_url"],
                                    "size": x.get("size", 0)} for x in data.get("assets", [])]

def asset_score(name, os_key):
    n = name.lower()
    if re.search(r"sha256|sha512|checksum|\.sig$|\.asc$|sbom|source", n): return -1
    s = 0
    if os_key == "windows":
        if re.search(r"darwin|macos|linux|android", n): return -1
        if re.search(r"windows|win32|win64|[-_]win[-_.]", n): s += 4
        if n.endswith((".exe", ".msi")): s += 5
    elif os_key == "macos":
        if re.search(r"windows|win32|win64|linux|android", n): return -1
        if re.search(r"darwin|macos|[-_]mac[-_.]", n): s += 4
        if n.endswith((".dmg", ".pkg")): s += 5
    elif os_key == "linux":
        if re.search(r"windows|win32|win64|darwin|macos|android", n): return -1
        if "linux" in n: s += 4
        if n.endswith((".appimage", ".deb", ".rpm")): s += 5
    if re.search(r"x86_64|amd64|x64|universal", n): s += 1
    if n.endswith((".zip", ".tar.gz", ".tgz")): s += 1
    return s

def pick_asset(assets, os_key):
    best, bs = None, 0
    for x in assets or []:
        s = asset_score(x["name"], os_key)
        if s > bs: best, bs = x, s
    return best

def download_url(a, os_key, opener=None):
    tag, assets = latest_assets(a, opener)
    x = pick_asset(assets, os_key)
    if x: return x["url"], x["name"], tag
    return a["zip"], a["id"].split("/")[-1] + "-source.zip", tag

# ---- commands ----
def cmd_list(args):
    u = ui(args.lang)
    print(u["pinned"], "·", u["sub"])
    for a in apps():
        if args.category and a["cat"] != args.category: continue
        print(f"- {app_name(a, args.lang)} ({a['id']}) [{u[a['cat']]}] {tagline(a, args.lang)}")
    return 0

def cmd_charts(args):
    u = ui(args.lang)
    print(u["charts"])
    for c in CATALOG.get("charts", []):
        print(f"- {c['id']:<14} {u.get('chart_' + c['id'], c['id'])}  ({chart_query(c['id'])})")
    return 0

def cmd_search(args):
    u = ui(args.lang)
    query = chart_query(args.chart) if args.chart else " ".join(args.query).strip()
    if not query:
        print("usage: search <words...> | search --chart top|ai|security|productivity|system|dev|game|media|rising",
              file=sys.stderr); return 2
    try:
        total, items = search_repositories(query, sort=args.sort, limit=args.limit, page=args.page)
    except Exception as e:
        print(u["rateLimit"] if "403" in str(e) or "429" in str(e) else f"{u['offline']} ({e})",
              file=sys.stderr); return 1
    print(f"{total} {u['results']} · {query}")
    # online apps: names + descriptions auto-translated into UI language
    names, descs = translate_repo_names_and_descriptions(items, args.lang)
    base = (args.page - 1) * args.limit
    for i, (r, n, d) in enumerate(zip(items, names, descs), 1):
        print_repo(r, base + i, desc=d, name=n)
    return 0

def cmd_show(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    u = ui(args.lang)
    if "tag" in a:  # pinned
        print(app_name(a, args.lang), "·", tagline(a, args.lang))
        print(app_desc(a, args.lang))
        print(u["features"] + ":")
        for f in app_feat(a, args.lang): print(" -", f)
    else:
        try:
            r = github_get_json(a["api"])
            names, descs = translate_repo_names_and_descriptions(
                [r], args.lang)
            print_repo(r, desc=descs[0], name=names[0])
            if r.get("topics"): print("topics:", ", ".join(r["topics"]))
        except Exception as e:
            print(a["id"], f"({u['offline']}: {e})")
    try:
        print_audit(audit_app(a), args.lang)
    except Exception as e:
        print(f"🛡 audit failed ({e}); not verified safe")
    print(u["repo"] + ":", a["repo"]); print(u["releases"] + ":", a["releases"])
    print(u["code"] + ":", a["repo"] + "/tree/main")
    return 0

def cmd_code(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    path = (args.path or "").strip("/")
    url = a["api"] + "/contents/" + urllib.parse.quote(path)
    try:
        data = github_get_json(url)
    except Exception as e:
        print(ui(args.lang)["offline"], f"({e})", file=sys.stderr); return 1
    if isinstance(data, list):
        for x in sorted(data, key=lambda x: (x["type"] != "dir", x["name"])):
            print(("▸ " if x["type"] == "dir" else "· ") + x["path"],
                  f"({x['size']} B)" if x.get("size") else "")
    else:  # single file
        if data.get("encoding") == "base64" and data.get("content"):
            text = base64.b64decode(data["content"]).decode("utf-8", "replace")
            print(text[:60000])
        else:
            print(data.get("download_url") or data.get("html_url") or "")
    return 0

def print_audit(result, lang="zh-CN"):
    from .safety import label
    mark = {True: "✓", False: "✗", None: "!"}
    print(f"🛡 {label('score', lang)} {result['score']}/100 · "
          f"{label(result['level'], lang)}")
    for c in result["checks"]:
        pts = f" ({c['points']}/{c['max']})" if c["max"] else ""
        detail = f" · {c['detail']}" if c["detail"] not in ("", "ours") else ""
        print(f"  {mark[c['ok']]} {label(c['key'], lang)}{pts}{detail}")
    print("  " + label("note", lang))

def audit_app(a):
    """Safety audit for a pinned app (known packaging) or any repo."""
    from .safety import audit_repo, score_repo
    if "tag" in a:
        result = score_repo({"full_name": f"{CATALOG['owner']}/{a['id']}",
                             "owner": {"login": CATALOG["owner"]}},
                            None, pinned=True)
        result["repo"] = f"{CATALOG['owner']}/{a['id']}"
        return result
    return audit_repo(a["id"])

def cmd_audit(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    try:
        result = audit_app(a)
    except Exception as e:
        print(f"audit failed ({e}); not verified safe", file=sys.stderr); return 1
    print(result["repo"])
    print_audit(result, args.lang)
    return 0 if result["can_download"] else 3

def cmd_download(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    os_key = args.os or detect_os()
    # safety audit gate: every download is reviewed first
    try:
        result = audit_app(a)
    except Exception as e:
        if not args.force:
            print(f"🛡 audit failed ({e}); download blocked, "
                  "use --force to override", file=sys.stderr); return 3
        print(f"🛡 audit failed ({e}); --force given, continuing",
              file=sys.stderr)
        result = None
    if result:
        print_audit(result, args.lang)
        if not result["can_download"] and not args.force and not args.dry_run:
            print("🛡 risky: download blocked, use --force to override",
                  file=sys.stderr); return 3
    url, name, tag = download_url(a, os_key)
    print(f"{a['id']} {tag or ''} ({os_key}): {url}")
    if args.dry_run: return 0
    dest = Path(args.dest or ".").expanduser(); dest.mkdir(parents=True, exist_ok=True)
    out = dest / name
    headers = {"User-Agent": "github-app-store"}
    if os.environ.get("GITHUB_TOKEN") and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk: break
            f.write(chunk)
    print("saved:", out, out.stat().st_size, "bytes")
    if getattr(args, "install", False):
        from . import updates
        if name.endswith("-source.zip"):
            print("source zip cannot be installed as an app",
                  file=sys.stderr); return 1
        display = app_name(a, args.lang) if "tag" in a else a["id"].split("/")[-1]
        try:
            result = updates.install_package(a["id"], display, out,
                                             version=(tag or "").lstrip("v"))
        except Exception as e:
            print(f"install failed: {e}", file=sys.stderr); return 1
        if result.get("installer_launched"):
            print("system installer opened — follow its prompts")
        else:
            print("installed:", result["path"])
            for link in result.get("shortcuts") or []:
                print("shortcut:", link)
    return 0

def cmd_install(args):
    """Download + install to this computer (desktop / start-menu shortcuts)."""
    args.install = True
    args.dest = args.dest or str(Path.home() / "Downloads")
    args.dry_run = False
    return cmd_download(args)

def cmd_uninstall(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    from . import updates
    result = updates.uninstall_app(a["id"])
    if not result.get("ok"):
        print(result.get("error", "uninstall failed"), file=sys.stderr); return 1
    print("uninstalled:", result.get("name", a["id"]))
    return 0

def cmd_installed(args):
    from . import updates
    rows = updates.installed_apps()
    if not rows:
        print("no apps installed through the store yet"); return 0
    for app_id, rec in sorted(rows.items()):
        print(f"- {rec.get('name', app_id)} ({app_id}) "
              f"v{rec.get('version','')}  {rec.get('path','')}")
    return 0

def cmd_launch(args):
    a = resolve_app(args.app)
    if not a: print("unknown app (use a pinned id or owner/repo):", args.app, file=sys.stderr); return 2
    from . import updates
    result = updates.open_app(a["id"])
    if not result.get("ok"):
        print(result.get("error", "not installed"), file=sys.stderr); return 1
    print("opened:", result.get("path", ""))
    return 0

def index_html_path():
    for p in [Path(__file__).resolve().parents[2] / "index.html",
              Path.cwd() / "index.html"]:
        if p.exists(): return p
    return None

def cmd_update(args):
    """Store self-update (not an app in the store): check Releases,
    download this system's package unless --check."""
    from . import updates
    zh = args.lang == "zh-CN"
    info = updates.check_software_update()
    if info["error"]:
        print(("商店更新检查失败（可能离线）: " if zh else
               "Store update check failed (offline?): ") + info["error"],
              file=sys.stderr)
        return 1
    if not info["update"]:
        print(("商店已是最新版（%s）。" if zh else
               "The store is up to date (%s).") % info["current"])
        return 0
    print(("商店自身有新版 %s（当前 %s）。" if zh else
           "A new version of the store itself is available: %s (you have %s).")
          % (info["latest"], info["current"]))
    if args.check:
        print(info["url"]); return 0
    if not info["asset"]:
        print(info["url"], file=sys.stderr); return 1
    path = updates.download_update(info["asset"])
    print(("已下载到 %s，运行它即可替换当前商店。" if zh else
           "Downloaded to %s — run it to replace this store.") % path)
    return 0

def cmd_updates(args):
    """Check latest versions of all 16 pinned apps."""
    from . import updates as upd
    zh = args.lang == "zh-CN"
    repos = [f"{CATALOG['owner']}/{a['id']}" for a in apps()]
    for a, info in zip(apps(), upd.check_app_updates(repos)):
        if info["error"]:
            print(f"{a['id']}: " + ("检查失败 " if zh else "check failed ")
                  + info["error"])
        else:
            asset = (info["asset"] or {}).get("name", "")
            print(f"{a['id']}: v{info['latest']}" + (f"  {asset}" if asset else ""))
    return 0

def cmd_serve(args):
    import functools, http.server, socketserver
    p = index_html_path()
    if not p: print("index.html not found", file=sys.stderr); return 2
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(p.parent))
    with socketserver.TCPServer(("127.0.0.1", args.port), handler) as srv:
        url = f"http://127.0.0.1:{args.port}/index.html"
        print(url)
        if not args.no_open: webbrowser.open(url)
        try: srv.serve_forever()
        except KeyboardInterrupt: pass
    return 0

def cmd_open(args):
    p = index_html_path()
    if not p: print("index.html not found", file=sys.stderr); return 2
    print(p.as_uri())
    if not args.no_open: webbrowser.open(p.as_uri())
    return 0

def main(argv=None):
    ap = argparse.ArgumentParser(prog="github-app-store",
        description="Software store for all of GitHub: search, charts, code, one-click Release download; our 15 pinned (10 languages)")
    ap.add_argument("--lang", default=os.environ.get("GITHUB_APP_STORE_LANG", "zh-CN"))
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("list", help="our pinned 16"); p.add_argument("--category", choices=["security", "ai", "productivity", "system"])
    sub.add_parser("charts", help="category charts")
    p = sub.add_parser("search", help="search all of GitHub")
    p.add_argument("query", nargs="*"); p.add_argument("--chart", choices=[c["id"] for c in CATALOG.get("charts", [])])
    p.add_argument("--sort", choices=["stars", "forks", "updated", ""], default="stars")
    p.add_argument("--limit", type=int, default=20); p.add_argument("--page", type=int, default=1)
    p = sub.add_parser("show", help="pinned id or owner/repo"); p.add_argument("app")
    p = sub.add_parser("code", help="list/read code: pinned id or owner/repo [path]")
    p.add_argument("app"); p.add_argument("path", nargs="?")
    p = sub.add_parser("download", help="pinned id or owner/repo: latest Release for your OS")
    p.add_argument("app"); p.add_argument("--os", choices=["windows", "macos", "linux"])
    p.add_argument("--dest"); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true",
                   help="download even if the safety audit says risky")
    p.add_argument("--install", action="store_true",
                   help="install to this computer after downloading")
    p = sub.add_parser("install", help="download + install locally with shortcuts")
    p.add_argument("app"); p.add_argument("--os", choices=["windows", "macos", "linux"])
    p.add_argument("--dest"); p.add_argument("--force", action="store_true",
                   help="install even if the safety audit says risky")
    p = sub.add_parser("uninstall", help="remove a store-installed app")
    p.add_argument("app")
    sub.add_parser("installed", help="list apps installed through the store")
    p = sub.add_parser("launch", help="open an installed app")
    p.add_argument("app")
    p = sub.add_parser("audit", help="safety audit score: pinned id or owner/repo")
    p.add_argument("app")
    p = sub.add_parser("serve"); p.add_argument("--port", type=int, default=8765)
    p.add_argument("--no-open", action="store_true")
    p = sub.add_parser("open"); p.add_argument("--no-open", action="store_true")
    sub.add_parser("updates", help="check latest versions of all pinned apps")
    p = sub.add_parser("update", help="check/download a newer store itself")
    p.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    args.lang = normalize_lang(args.lang)
    fn = {"list": cmd_list, "charts": cmd_charts, "search": cmd_search, "show": cmd_show,
          "code": cmd_code, "download": cmd_download, "audit": cmd_audit,
          "install": cmd_install, "uninstall": cmd_uninstall,
          "installed": cmd_installed, "launch": cmd_launch,
          "serve": cmd_serve, "open": cmd_open, "update": cmd_update,
          "updates": cmd_updates}.get(args.cmd)
    if not fn: ap.print_help(); return 0
    return fn(args)

if __name__ == "__main__":
    raise SystemExit(main())
