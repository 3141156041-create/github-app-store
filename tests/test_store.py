import io, json, sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from github_app_store import cli
from github_app_store.catalog_data import CATALOG

EXPECTED = ["agent-skill-auditor","hackintosh-helper","local-llm-helper","ai-wallet-guard",
            "agent-guard","memory-vault","ai-anti-scam","ai-privacy-scrub","agent-undo"]

class FakeResp(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): self.close()

def fake_opener(payload):
    return lambda req, timeout=15: FakeResp(json.dumps(payload).encode())

class TestCatalog(unittest.TestCase):
    def test_nine_apps(self):
        self.assertEqual(sorted(a["id"] for a in CATALOG["apps"]), sorted(EXPECTED))
    def test_urls(self):
        for a in CATALOG["apps"]:
            self.assertEqual(a["repo"], f"https://github.com/3141156041-create/{a['id']}")
            self.assertTrue(a["releases"].endswith("/releases"))
            self.assertTrue(a["zip"].endswith("/archive/refs/heads/main.zip"))
            self.assertIn(a["cat"], {"security","ai","productivity","system"})
    def test_ten_languages_complete(self):
        self.assertEqual(len(CATALOG["langs"]), 10)
        keys = set(CATALOG["ui"]["en"])
        for lang in CATALOG["langs"]:
            self.assertEqual(set(CATALOG["ui"][lang]), keys, lang)
            for a in CATALOG["apps"]:
                self.assertEqual(len(a["tag"]), 10, a["id"])
                self.assertTrue(all(a["tag"]))
    def test_catalog_json_matches(self):
        on_disk = json.loads((ROOT/"catalog.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, CATALOG)
    def test_html_single_file(self):
        html = (ROOT/"index.html").read_text(encoding="utf-8")
        self.assertEqual(html, (ROOT/"docs/index.html").read_text(encoding="utf-8"))
        for app_id in EXPECTED: self.assertIn(app_id, html)
        for token in ["releases/latest","/contents/","browser_download_url","localStorage","rtl"]:
            self.assertIn(token, html)
        self.assertNotIn("__CATALOG__", html)
    def test_readmes_ten(self):
        for suffix in ["md","zh-CN.md","ja.md","ko.md","es.md","fr.md","de.md","pt.md","ru.md","ar.md"]:
            self.assertTrue((ROOT/f"README.{suffix}").exists(), suffix)

class TestCli(unittest.TestCase):
    def test_normalize_lang(self):
        self.assertEqual(cli.normalize_lang("zh"), "zh-CN")
        self.assertEqual(cli.normalize_lang("en_US.UTF-8"), "en")
        self.assertEqual(cli.normalize_lang("jp"), "ja")
        self.assertEqual(cli.normalize_lang("xx"), "en")
    def test_list_and_show(self):
        self.assertEqual(cli.main(["--lang","en","list"]), 0)
        self.assertEqual(cli.main(["show","agent-guard"]), 0)
        self.assertEqual(cli.main(["show","nope"]), 2)
    def test_pick_asset_and_fallback(self):
        assets=[{"name":"x-windows.exe","url":"u1","size":1},{"name":"x-linux","url":"u2","size":1}]
        self.assertEqual(cli.pick_asset(assets,"linux")["url"],"u2")
        self.assertIsNone(cli.pick_asset(assets,"macos"))
        a=cli.find("agent-guard")
        url,name,tag=cli.download_url(a,"windows",opener=fake_opener(
            {"tag_name":"v0.1.0","assets":[{"name":"agent-guard-windows.exe",
             "browser_download_url":"https://example.com/a.exe","size":3}]}))
        self.assertEqual((url,tag),("https://example.com/a.exe","v0.1.0"))
        url,name,tag=cli.download_url(a,"windows",opener=lambda req,timeout=15:(_ for _ in ()).throw(OSError()))
        self.assertEqual(url,a["zip"])
    def test_download_dry_run(self):
        # dry-run still queries API; offline falls back to zip, must not crash
        self.assertEqual(cli.main(["download","memory-vault","--os","linux","--dry-run"]),0)
    def test_open_no_open(self):
        self.assertEqual(cli.main(["open","--no-open"]),0)

if __name__ == "__main__":
    unittest.main()
