"""Local GitHub App Store: list / show / download / serve. Zero dependencies."""
import argparse, json, os, platform, sys, urllib.request, webbrowser
from pathlib import Path
from .catalog_data import CATALOG

LANGS = CATALOG["langs"]
ALIASES = {"zh": "zh-CN", "cn": "zh-CN", "jp": "ja", "kr": "ko", "pt-br": "pt"}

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
def detect_os():
    s = platform.system().lower()
    return "windows" if s.startswith("win") else "macos" if s == "darwin" else "linux"

def latest_assets(a, opener=None):
    """Return (tag, [{name,url,size}]) from GitHub API, or (None, [])."""
    req = urllib.request.Request(a["api"] + "/releases/latest",
                                 headers={"Accept": "application/vnd.github+json",
                                          "User-Agent": "github-app-store"})
    try:
        with (opener or urllib.request.urlopen)(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
    except Exception:
        return None, []
    return data.get("tag_name"), [{"name": x["name"], "url": x["browser_download_url"],
                                    "size": x.get("size", 0)} for x in data.get("assets", [])]

def pick_asset(assets, os_key):
    for x in assets:
        if os_key in x["name"].lower(): return x
    return None

def download_url(a, os_key, opener=None):
    tag, assets = latest_assets(a, opener)
    x = pick_asset(assets, os_key)
    return (x["url"], x["name"], tag) if x else (a["zip"], a["id"] + "-main.zip", tag)

def cmd_list(args):
    u = ui(args.lang)
    print(u["title"], "·", u["sub"])
    for a in apps():
        if args.category and a["cat"] != args.category: continue
        print(f"- {a['id']:<22} [{u[a['cat']]}] {tagline(a, args.lang)}")
    return 0

def cmd_show(args):
    a = find(args.app)
    if not a: print("unknown app:", args.app, file=sys.stderr); return 2
    u = ui(args.lang)
    print(a["id"], "·", tagline(a, args.lang))
    print(a["desc_zh"] if args.lang == "zh-CN" else a["desc_en"])
    print(u["features"] + ":")
    for f in (a["feat_zh"] if args.lang == "zh-CN" else a["feat_en"]): print(" -", f)
    print(u["repo"] + ":", a["repo"]); print(u["releases"] + ":", a["releases"])
    print(u["code"] + ":", a["repo"] + "/tree/main")
    return 0

def cmd_download(args):
    a = find(args.app)
    if not a: print("unknown app:", args.app, file=sys.stderr); return 2
    os_key = args.os or detect_os()
    url, name, tag = download_url(a, os_key)
    print(f"{a['id']} {tag or ''} ({os_key}): {url}")
    if args.dry_run: return 0
    dest = Path(args.dest or ".").expanduser(); dest.mkdir(parents=True, exist_ok=True)
    out = dest / name
    req = urllib.request.Request(url, headers={"User-Agent": "github-app-store"})
    with urllib.request.urlopen(req, timeout=120) as r, open(out, "wb") as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk: break
            f.write(chunk)
    print("saved:", out, out.stat().st_size, "bytes")
    return 0

def index_html_path():
    for p in [Path(__file__).resolve().parents[2] / "index.html",
              Path.cwd() / "index.html"]:
        if p.exists(): return p
    return None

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
        description="Browse, inspect and download 9 open-source apps (10 languages)")
    ap.add_argument("--lang", default=os.environ.get("GITHUB_APP_STORE_LANG", "zh-CN"))
    sub = ap.add_subparsers(dest="cmd")
    p = sub.add_parser("list"); p.add_argument("--category", choices=["security", "ai", "productivity", "system"])
    p = sub.add_parser("show"); p.add_argument("app")
    p = sub.add_parser("download"); p.add_argument("app")
    p.add_argument("--os", choices=["windows", "macos", "linux"]); p.add_argument("--dest")
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("serve"); p.add_argument("--port", type=int, default=8765)
    p.add_argument("--no-open", action="store_true")
    p = sub.add_parser("open"); p.add_argument("--no-open", action="store_true")
    args = ap.parse_args(argv)
    args.lang = normalize_lang(args.lang)
    fn = {"list": cmd_list, "show": cmd_show, "download": cmd_download,
          "serve": cmd_serve, "open": cmd_open}.get(args.cmd)
    if not fn: ap.print_help(); return 0
    return fn(args)

if __name__ == "__main__":
    raise SystemExit(main())
