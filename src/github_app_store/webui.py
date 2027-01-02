# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Desktop window for the store: clean web UI in an app-mode window.

Zero dependencies. Serves the single-file store page on 127.0.0.1 and opens
it like a native app: pywebview if installed, else Edge/Chrome ``--app``
window (no address bar), else the default browser. The page pings the local
server; when the window closes the pings stop and this process exits, so a
windowed exe never lingers invisibly.
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import __version__, auth, translate, updates
from .catalog_data import CATALOG
from .store_html import HTML

TITLE = "GitHub 软件商店"
_DL_PROGRESS = {}  # app id -> percent, for the download button
# Same glyph as assets/icon.svg, flattened to a solid fill for the
# clean UI (no gradient / glass / glow anywhere in the window).
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="232" fill="#2b3448"/>'
    '<g stroke="none"><rect x="300" y="300" width="176" height="176" '
    'rx="52" fill="#fff"/><rect x="548" y="300" width="176" height="176" '
    'rx="52" fill="#fff"/><rect x="300" y="548" width="176" height="176" '
    'rx="52" fill="#fff"/><rect x="548" y="548" width="176" height="176" '
    'rx="52" fill="#5b8def"/></g></svg>'
)


def render_html(desktop=False):
    catalog = json.dumps(CATALOG, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__CATALOG_JSON__", catalog)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__VERSION__", __version__)
                .replace("__DESKTOP__", "true" if desktop else "false"))


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def make_server(port=0):
    html = render_html(desktop=True).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path.startswith("/__ping"):
                self.server.last_ping = time.time()
                body = b"ok"
            elif self.path.split("?")[0] in ("/", "/index.html"):
                self.server.last_ping = time.time()
                body = html
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type",
                             "text/html; charset=utf-8" if body is html
                             else "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _send_json(self, payload, status=200):
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            # Store self-update + pinned apps update check/download.
            self.server.last_ping = time.time()
            payload = {}
            try:
                length = int(self.headers.get("Content-Length") or 0)
                if length:
                    payload = json.loads(self.rfile.read(length) or b"{}")
            except Exception:
                payload = {}
            if self.path == "/api/check-update":
                return self._send_json(updates.check_software_update())
            if self.path == "/api/download-update":
                info = updates.check_software_update()
                if not info["asset"]:
                    return self._send_json({"error": "no asset"}, 400)
                try:
                    path = updates.download_update(info["asset"])
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 500)
                # Windows self-update downloads the setup installer:
                # launch it so updating means installing, not running a
                # portable exe from Downloads.
                if updates._is_installer_package(path):
                    updates.open_path(path)
                else:
                    updates.open_path(os.path.dirname(path))
                return self._send_json({"ok": True, "path": path,
                                        "latest": info["latest"]})
            if self.path == "/api/check-app-updates":
                repos = [f"{CATALOG['owner']}/{a['id']}"
                         for a in CATALOG["apps"]]
                ids = [a["id"] for a in CATALOG["apps"]]
                # also check online apps installed on this computer, so
                # the updates page covers everything the store installed
                for repo in payload.get("repos") or []:
                    repo = str(repo)
                    if (repo not in repos and ".." not in repo
                            and updates._REPO_RE.fullmatch(repo)):
                        repos.append(repo)
                        ids.append(repo)
                found = updates.check_app_updates(repos)
                for app_id, info in zip(ids, found):
                    info["id"] = app_id
                return self._send_json({"apps": found})
            if self.path == "/api/download-app":
                # download + install to this computer (not just Downloads)
                app_id = str(payload.get("id") or "")
                if app_id not in {a["id"] for a in CATALOG["apps"]}:
                    return self._send_json({"error": "unknown app"}, 400)
                repo = f"{CATALOG['owner']}/{app_id}"
                name = str(payload.get("name") or app_id)[:80]
                _DL_PROGRESS[app_id] = 0
                try:
                    done = updates.download_and_install(
                        repo, app_id, name,
                        progress=lambda pct: _DL_PROGRESS.__setitem__(
                            app_id, pct))
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 500)
                finally:
                    _DL_PROGRESS.pop(app_id, None)
                return self._send_json({"ok": True, **done})
            if self.path == "/api/install-repo":
                # any online app: download + install locally the same way
                repo = str(payload.get("repo") or "")
                if not updates._REPO_RE.fullmatch(repo) or ".." in repo:
                    return self._send_json({"error": "bad repo"}, 400)
                name = str(payload.get("name") or repo.split("/")[-1])[:80]
                _DL_PROGRESS[repo] = 0
                try:
                    done = updates.download_and_install(
                        repo, repo, name,
                        progress=lambda pct: _DL_PROGRESS.__setitem__(
                            repo, pct))
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 500)
                finally:
                    _DL_PROGRESS.pop(repo, None)
                return self._send_json({"ok": True, **done})
            if self.path == "/api/install-downloaded":
                # already in Downloads from before: install without
                # downloading again
                app_id = str(payload.get("id") or "")
                if app_id not in {a["id"] for a in CATALOG["apps"]}:
                    return self._send_json({"error": "unknown app"}, 400)
                package = updates.find_local_app(app_id)
                if not package:
                    return self._send_json({"error": "not downloaded"}, 400)
                name = str(payload.get("name") or app_id)[:80]
                version = str(payload.get("version") or "")[:32]
                try:
                    done = updates.install_package(app_id, name, package,
                                                   version=version)
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 500)
                return self._send_json({"ok": True, **done})
            if self.path == "/api/local-apps":
                ids = [a["id"] for a in CATALOG["apps"]]
                return self._send_json({"apps": updates.local_apps(ids)})
            if self.path in ("/api/open-app", "/api/uninstall-app"):
                app_id = str(payload.get("id") or "")
                known = app_id in {a["id"] for a in CATALOG["apps"]} or \
                    bool(updates._REPO_RE.fullmatch(app_id))
                if not known or ".." in app_id:
                    return self._send_json({"error": "unknown app"}, 400)
                if self.path == "/api/open-app":
                    return self._send_json(updates.open_app(app_id))
                return self._send_json(updates.uninstall_app(app_id))
            if self.path == "/api/auth/status":
                return self._send_json(auth.status())
            if self.path == "/api/auth/login-token":
                try:
                    user = auth.login_with_token(
                        str(payload.get("token") or ""))
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 400)
                return self._send_json({"ok": True, "user": user})
            if self.path == "/api/auth/logout":
                auth.clear_auth()
                return self._send_json({"ok": True})
            if self.path == "/api/auth/device-start":
                try:
                    flow = auth.start_device_flow()
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 400)
                return self._send_json({"ok": True, **flow})
            if self.path == "/api/auth/device-poll":
                try:
                    state, user, interval = auth.poll_device_flow(
                        str(payload.get("device_code") or ""))
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 400)
                return self._send_json({"state": state, "user": user,
                                        "interval": interval})
            if self.path in ("/api/auth/starred", "/api/auth/my-repos"):
                try:
                    repos = (auth.starred_repos()
                             if self.path.endswith("starred")
                             else auth.my_repos())
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 400)
                return self._send_json({"repos": repos})
            if self.path == "/api/auth/star":
                repo = str(payload.get("repo") or "")
                if not updates._REPO_RE.fullmatch(repo) or ".." in repo:
                    return self._send_json({"error": "bad repo"}, 400)
                action = str(payload.get("action") or "check")
                try:
                    if action == "check":
                        return self._send_json(
                            {"starred": auth.is_starred(repo)})
                    auth.set_star(repo, star=(action == "star"))
                    return self._send_json(
                        {"ok": True, "starred": action == "star"})
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 400)
            if self.path == "/api/gh-proxy":
                # Page API calls go through here so the login token
                # stays in this process and never reaches page JS.
                url = str(payload.get("url") or "")
                if not url.startswith("https://api.github.com/"):
                    return self._send_json({"error": "bad url"}, 400)
                # POST is for posting app comments as the logged-in
                # user; only the store repo's issues may be written.
                method = str(payload.get("method") or "GET").upper()
                body = None
                headers = auth.auth_headers()
                if method == "POST":
                    if not url.startswith(
                            "https://api.github.com/repos/"
                            "3141156041-create/github-app-store/issues"):
                        return self._send_json({"error": "bad url"}, 400)
                    body = json.dumps(payload.get("body") or {},
                                      ensure_ascii=False).encode("utf-8")
                    headers["Content-Type"] = "application/json"
                elif method != "GET":
                    return self._send_json({"error": "bad method"}, 400)
                req = urllib.request.Request(
                    url, data=body, headers=headers, method=method)
                try:
                    with urllib.request.urlopen(req, timeout=20) as resp:
                        data = json.loads(
                            resp.read().decode("utf-8", "replace"))
                    return self._send_json({"ok": True, "data": data})
                except urllib.error.HTTPError as exc:
                    return self._send_json({"error": str(exc.code)},
                                           exc.code)
                except Exception as exc:
                    return self._send_json({"error": str(exc)}, 502)
            if self.path == "/api/translate":
                # Online app names/descriptions/comments -> UI language.
                # Server-side so no CORS and the endpoint race/timeouts
                # in translate.py apply (page fetch to
                # translate.googleapis.com hangs in mainland China).
                texts = payload.get("texts") or []
                if not isinstance(texts, list) or len(texts) > 60:
                    return self._send_json({"error": "bad texts"}, 400)
                texts = [str(t)[:2000] for t in texts]
                lang = str(payload.get("lang") or "zh-CN")
                return self._send_json(
                    {"texts": translate.translate_texts(texts, lang)})
            if self.path == "/api/download-progress":
                app_id = str(payload.get("id") or "")
                return self._send_json(
                    {"id": app_id, "pct": _DL_PROGRESS.get(app_id)})
            return self._send_json({"error": "not found"}, 404)

        def log_message(self, *args):
            pass

    srv = _Server(("127.0.0.1", port), Handler)
    srv.last_ping = time.time()
    return srv


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""), os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
        names += ["msedge", "chrome"]
    elif sys.platform == "darwin":
        names += ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "microsoft-edge", "google-chrome"]
    else:
        names += ["microsoft-edge", "google-chrome", "google-chrome-stable",
                  "chromium", "chromium-browser", "brave-browser"]
    found = []
    for n in names:
        path = n if os.path.isfile(n) else shutil.which(n)
        if path and path not in found:
            found.append(path)
    return found


def _open_app_window(url):
    """Open url as a clean app window; return the Popen or None."""
    for exe in _browser_candidates():
        profile = Path.home() / ".cache" / "github-app-store" / "browser-profile"
        try:
            profile.mkdir(parents=True, exist_ok=True)
            return subprocess.Popen(
                [exe, f"--app={url}", "--window-size=1180,800",
                 f"--user-data-dir={profile}", "--no-first-run",
                 "--disable-extensions"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            continue
    return None


def main(argv=None):
    srv = make_server()
    port = srv.server_address[1]
    url = f"http://127.0.0.1:{port}/"
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    try:
        try:
            import webview  # optional: true native window when available
            webview.create_window(TITLE, url, width=1180, height=800,
                                  min_size=(860, 560))
            webview.start()
            return 0
        except ImportError:
            pass
        proc = _open_app_window(url)
        if proc is None:
            webbrowser.open(url)
        # Exit once the window is gone: browser process ends, or page pings stop.
        while True:
            time.sleep(1)
            if proc is not None and proc.poll() is not None:
                break
            if time.time() - srv.last_ping > 20:
                break
        return 0
    finally:
        srv.shutdown()
        srv.server_close()


def self_test():
    """Headless smoke test: page renders and serves; no GUI needed."""
    html = render_html(desktop=True)
    for token in ("search/repositories", "chartQuery", "data-chart", "loadMore",
                  "pinned", "pickAsset", "assetScore", "gas-search:",
                  "agent-skill-auditor", "hackintosh-helper",
                  "checkStoreUpdate", "/api/check-update", "bicon",
                  "checkAppUpdates", "/api/check-app-updates",
                  "/api/download-app", "pageUpdates",
                  "/api/open-app", "/api/local-apps", "openApp",
                  "/api/install-repo", "/api/install-downloaded",
                  "/api/uninstall-app", "installBtn", "uninstallApp",
                  "safetyScore", "safetyBadge", "safetyPanel", "auditGate",
                  "loginGithub", "openLogin", "authUser", "myStarred",
                  "myRepos", "/api/auth/status", "/api/auth/login-token",
                  "/api/auth/starred", "/api/gh-proxy", "starBtn",
                  "commentsSection", "loadComments", "postComment",
                  "translateReviews", "data-comment-body", "/api/translate",
                  "clients5.google.com", "TR_SEED"):
        assert token in html, token
    srv = make_server()
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{srv.server_address[1]}/"
        with urllib.request.urlopen(url, timeout=10) as resp:
            body = resp.read().decode("utf-8")
        assert resp.status == 200 and "GitHub Software Store" in body
    finally:
        srv.shutdown()
        srv.server_close()
    print("self-test ok: store page served")
    return 0


if __name__ == "__main__":
    if "--export" in sys.argv:
        out = render_html(desktop=False)
        for target in sys.argv[sys.argv.index("--export") + 1:]:
            Path(target).write_text(out, encoding="utf-8")
            print("wrote", target)
    elif "--self-test" in sys.argv:
        raise SystemExit(self_test())
    else:
        raise SystemExit(main())
