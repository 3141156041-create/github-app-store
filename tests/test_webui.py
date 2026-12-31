"""Clean web store window tests: render, serve, exported pages in sync."""
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
ROOT = os.path.join(os.path.dirname(__file__), "..")

from github_app_store import webui  # noqa: E402


class WebuiTest(unittest.TestCase):
    def test_render_clean_store(self):
        html = webui.render_html()
        for token in ("发现", "我们的软件", "获取", "agent-guard",
                      "hackintosh-helper", "search/repositories",
                      "data-chart", "pickAsset", "prefers-color-scheme"):
            self.assertIn(token, html)
        # clean, not flashy: no gradients / glass / glow effects
        for token in ("linear-gradient", "backdrop-filter", "box-shadow:0 0"):
            self.assertNotIn(token, html)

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


if __name__ == "__main__":
    unittest.main()
