"""Clean web store window tests: render, serve, exported pages in sync."""
import os
import sys
import threading
import unittest
import urllib.request
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
ROOT = os.path.join(os.path.dirname(__file__), "..")

from github_app_store import cli, updates, webui  # noqa: E402


class WebuiTest(unittest.TestCase):
    def test_render_clean_store(self):
        html = webui.render_html()
        for token in ("发现", "我们的软件", "获取", "agent-guard",
                      "hackintosh-helper", "search/repositories",
                      "data-chart", "pickAsset", "prefers-color-scheme",
                      'http-equiv="Cache-Control"',
                      "no-cache, no-store, must-revalidate"):
            self.assertIn(token, html)
        # reference dark storefront: hero gradient ok, still no glass/glow
        for token in ("探索", "创作", "工作", "游戏", "开发", "类别",
                      "精选 APP", "lights"):
            self.assertIn(token, html)
        for token in ("backdrop-filter",):
            self.assertNotIn(token, html)
        # operation flow: sections, categories, library, detail order
        for token in ("pageSection", "pageCategories", "pageLibrary",
                      "previewSection", "whatsNewSection", "loadReleaseInfo",
                      "autoCheck", "pinnedResults", "onlineResults",
                      "我的软件库", "按主题浏览软件", "预览", "最新动态",
                      "pageAccount", "openSwitchAccount", "切换账户",
                      "最近用过的账户", "退出并登录其他账户"):
            self.assertIn(token, html)

    def test_exported_pages_match_render(self):
        html = webui.render_html(desktop=False)
        for rel in ("index.html", "docs/index.html"):
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                self.assertEqual(f.read(), html, rel)

    def test_server_serves_page_and_ping(self):
        srv = webui.make_server()
        thread = threading.Thread(target=srv.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=5) as r:
                self.assertEqual(r.status, 200)
                self.assertIn("GitHub", r.read().decode("utf-8"))
            with urllib.request.urlopen(base + "/__ping", timeout=5) as r:
                self.assertEqual(r.read(), b"ok")
        finally:
            srv.shutdown()
            srv.server_close()

    def test_self_test(self):
        self.assertEqual(webui.self_test(), 0)

    def test_sidebar_icon_and_store_self_update_ui(self):
        html = webui.render_html(desktop=True)
        for token in ("bicon", "updsw", "checkStoreUpdate",
                      "storeNewVersion", "downloadStoreUpdate",
                      "/api/check-update", "/api/download-update",
                      "3141156041-create/github-app-store"):
            self.assertIn(token, html)
        # wording must not confuse store update with apps in the store
        self.assertIn("商店自身有新版（不是商店里的软件）", html)
        self.assertIn("检查商店自身更新", html)
        for token in ("backdrop-filter",):
            self.assertNotIn(token, html)


STORE_ASSETS = [
    {"name": "github-app-store-windows.exe",
     "browser_download_url": "https://example.com/w.exe"},
    {"name": "github-app-store-macos.zip",
     "browser_download_url": "https://example.com/m.zip"},
    {"name": "github-app-store-linux",
     "browser_download_url": "https://example.com/l"},
]


class StoreUpdatesTest(unittest.TestCase):
    def test_pick_asset_per_os(self):
        self.assertEqual(updates.pick_asset(STORE_ASSETS, "Windows")["name"],
                         "github-app-store-windows.exe")
        self.assertEqual(updates.pick_asset(STORE_ASSETS, "Darwin")["name"],
                         "github-app-store-macos.zip")
        self.assertEqual(updates.pick_asset(STORE_ASSETS, "Linux")["name"],
                         "github-app-store-linux")
        self.assertTrue(updates.is_newer("v9.9.9"))
        self.assertFalse(updates.is_newer("v0.0.1"))

    def test_check_update_mocked_and_offline(self):
        payload = {"tag_name": "v9.9.9",
                   "html_url": "https://example.com",
                   "assets": STORE_ASSETS}
        with mock.patch.object(updates, "_fetch_json",
                               return_value=payload):
            info = updates.check_software_update()
        self.assertTrue(info["update"])
        self.assertEqual(info["latest"], "9.9.9")
        self.assertIsNotNone(info["asset"])
        with mock.patch.object(updates, "_fetch_json",
                               side_effect=OSError("offline")), \
                mock.patch.object(updates, "_latest_tag_via_redirect",
                                  return_value=""):
            info = updates.check_software_update()
        self.assertFalse(info["update"])
        self.assertIn("offline", info["error"])

    def test_server_check_update_mocked(self):
        info = {"current": "0.6.0", "latest": "9.9.9", "update": True,
                "url": "https://example.com", "asset": None, "error": ""}
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            req = urllib.request.Request(
                base + "/api/check-update", data=b"{}",
                headers={"Content-Type": "application/json"})
            with mock.patch.object(updates, "check_software_update",
                                   return_value=info):
                with urllib.request.urlopen(req, timeout=5) as r:
                    import json
                    self.assertTrue(json.loads(r.read())["update"])
        finally:
            srv.shutdown()
            srv.server_close()

    def test_cli_update_check_mocked(self):
        info = {"current": "0.6.0", "latest": "9.9.9", "update": True,
                "url": "https://example.com", "asset": None, "error": ""}
        with mock.patch.object(updates, "check_software_update",
                               return_value=info):
            self.assertEqual(cli.main(["update", "--check"]), 0)

    def test_detect_os_and_pinned_latest(self):
        self.assertIn(cli.detect_os(), ("windows", "macos", "linux"))
        app = cli.find("memory-vault")
        self.assertIsNotNone(app)

        class FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, *a):
                pass

            def read(self):
                import json
                return json.dumps(
                    {"tag_name": "v9.9.9", "assets": [
                        {"name": "memory-vault-linux",
                         "browser_download_url": "https://example.com/l",
                         "size": 1},
                        {"name": "memory-vault-windows.exe",
                         "browser_download_url": "https://example.com/w",
                         "size": 1}]}).encode()

        tag, assets = cli.latest_assets(
            app, opener=lambda req, timeout=20: FakeResp())
        self.assertEqual(tag, "v9.9.9")  # pinned apps pull latest release
        self.assertEqual(cli.pick_asset(assets, "linux")["url"],
                         "https://example.com/l")
        self.assertEqual(cli.pick_asset(assets, "windows")["url"],
                         "https://example.com/w")


if __name__ == "__main__":
    unittest.main()


class AppUpdatesTest(unittest.TestCase):
    def test_updates_page_ui(self):
        html = webui.render_html(desktop=True)
        for token in ("软件更新", "检查全部更新", "全部更新", "pageUpdates",
                      "checkAppUpdates", "updateAllApps", "gas-downloaded",
                      "/api/check-app-updates", "/api/download-app"):
            self.assertIn(token, html)

    def test_check_app_update_mocked(self):
        payload = {"tag_name": "v9.9.9", "html_url": "https://example.com",
                   "assets": [
                       {"name": "liyu-agent-windows.exe",
                        "browser_download_url": "https://example.com/w.exe"},
                       {"name": "Liyu-Agent.apk",
                        "browser_download_url": "https://example.com/a.apk"},
                       {"name": "liyu-agent-linux",
                        "browser_download_url": "https://example.com/l"}]}
        with mock.patch.object(updates, "_fetch_json", return_value=payload):
            info = updates.check_app_update("3141156041-create/liyu-agent")
        self.assertEqual(info["latest"], "9.9.9")
        self.assertIsNotNone(info["asset"])
        self.assertNotIn("apk", info["asset"]["name"])
        with mock.patch.object(updates, "_fetch_json",
                               side_effect=OSError("offline")), \
                mock.patch.object(updates, "_latest_tag_via_redirect",
                                  return_value=""):
            bad = updates.check_app_update("3141156041-create/liyu-agent")
        self.assertIn("offline", bad["error"])
        self.assertEqual(updates.check_app_update("../evil")["error"],
                         "bad repo")

    def test_server_check_app_updates_mocked(self):
        srv = webui.make_server()
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            fake = lambda repos: [{"repo": r, "latest": "9.9.9", "url": "",
                                   "asset": None, "error": ""}
                                  for r in repos]
            req = urllib.request.Request(
                base + "/api/check-app-updates", data=b"{}",
                headers={"Content-Type": "application/json"})
            with mock.patch.object(updates, "check_app_updates", fake):
                with urllib.request.urlopen(req, timeout=5) as r:
                    import json
                    apps = json.loads(r.read())["apps"]
            self.assertEqual(len(apps), 16)
            self.assertEqual(apps[0]["id"], "github-app-store")
            # unknown app download is rejected
            req = urllib.request.Request(
                base + "/api/download-app", data=b'{"id":"nope"}',
                headers={"Content-Type": "application/json"})
            try:
                urllib.request.urlopen(req, timeout=5)
                self.fail("expected 400")
            except urllib.error.HTTPError as e:
                self.assertEqual(e.code, 400)
        finally:
            srv.shutdown()
            srv.server_close()


class FastDownloadTest(unittest.TestCase):
    def test_parallel_ranged_download(self):
        import http.server
        import os
        import tempfile
        data = os.urandom(6 * 1024 * 1024 + 12345)

        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                rng = self.headers.get("Range", "")
                if rng.startswith("bytes="):
                    a, b = rng[6:].split("-")
                    start = int(a)
                    end = int(b) if b else len(data) - 1
                    end = min(end, len(data) - 1)
                    body = data[start:end + 1]
                    self.send_response(206)
                    self.send_header("Content-Range",
                                     f"bytes {start}-{end}/{len(data)}")
                else:
                    body = data
                    self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *a):
                pass

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            url = f"http://127.0.0.1:{srv.server_address[1]}/app-windows.exe"
            seen = []
            with tempfile.TemporaryDirectory() as td:
                path = updates.download_update(
                    {"name": "app-windows.exe", "url": url},
                    progress=seen.append, dest_dir=td)
                with open(path, "rb") as f:
                    self.assertEqual(f.read(), data)
                self.assertFalse(os.path.exists(path + ".part"))
            self.assertEqual(seen[-1], 100)
        finally:
            srv.shutdown()
            srv.server_close()

    def test_speed_ui_tokens(self):
        html = webui.render_html(desktop=True)
        for token in ("preconnect", "download-progress", "cached.asset"):
            self.assertIn(token, html)


class AppNamesTest(unittest.TestCase):
    def test_pinned_names_localised(self):
        from github_app_store.catalog_data import CATALOG
        self.assertEqual(len(CATALOG["apps"]), 16)
        for a in CATALOG["apps"]:
            self.assertEqual(len(a["name"]), 10, a["id"])
            self.assertTrue(all(a["name"]), a["id"])
        by_id = {a["id"]: a for a in CATALOG["apps"]}
        self.assertEqual(cli.app_name(by_id["agent-guard"], "zh-CN"), "AI安全门卫")
        self.assertEqual(cli.app_name(by_id["agent-guard"], "en"), "AI Safety Gatekeeper")
        self.assertEqual(cli.app_name(by_id["memory-vault"], "ja"), "ローカル第二の脳")
        self.assertEqual(cli.app_name(by_id["social-radar"], "zh-CN"), "全球社交雷达")
        html = webui.render_html()
        self.assertIn("appName(a)", html)
        self.assertIn("AI安全门卫", html)
