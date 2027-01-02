# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Update-detection regression tests.

User report: "有新版本不显示更新". Root causes covered here:
- GitHub REST API rate limit (60/hr unauthenticated) made every check
  fail silently; the web redirect must still yield the newest tag.
- Apps installed from a manually downloaded exe had no recorded
  version, so they could never be flagged as having an update.
- The local version must also come from the system uninstall list /
  download record / file name, not only the store's own registry.
"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import updates, webui  # noqa: E402


class LatestTagTest(unittest.TestCase):
    def test_api_rate_limit_falls_back_to_redirect(self):
        with mock.patch.object(updates, "_fetch_json",
                               side_effect=OSError("403 rate limit")), \
                mock.patch.object(updates, "_latest_tag_via_redirect",
                                  return_value="9.9.9"), \
                mock.patch.object(
                    updates, "_candidate_asset",
                    return_value={"name": "liyu-agent-windows.exe",
                                  "url": "https://example.com/w.exe"}):
            info = updates.check_app_update("3141156041-create/liyu-agent")
        self.assertEqual(info["latest"], "9.9.9")
        self.assertEqual(info["error"], "")
        self.assertIsNotNone(info["asset"])

    def test_bulk_check_uses_redirect_not_api(self):
        with mock.patch.object(updates, "_latest_tag_via_redirect",
                               return_value="1.2.3"), \
                mock.patch.object(updates, "_fetch_json",
                                  side_effect=AssertionError("API used")):
            found = updates.check_app_updates(
                ["3141156041-create/agent-guard",
                 "someone/online-app"])
        self.assertEqual([f["latest"] for f in found], ["1.2.3", "1.2.3"])
        self.assertTrue(all(not f["error"] for f in found))

    def test_store_self_update_survives_rate_limit(self):
        with mock.patch.object(updates, "_fetch_json",
                               side_effect=OSError("403 rate limit")), \
                mock.patch.object(updates, "_latest_tag_via_redirect",
                                  return_value="99.0.0"), \
                mock.patch.object(updates, "_candidate_asset",
                                  return_value=None):
            info = updates.check_software_update()
        self.assertTrue(info["update"])
        self.assertEqual(info["latest"], "99.0.0")


class LocalVersionTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "Programs"
        self.state = Path(self.tmp.name) / "state"
        self.downloads = Path(self.tmp.name) / "Downloads"
        self.downloads.mkdir(parents=True)
        env = {"GITHUB_APP_STORE_INSTALL_ROOT": str(self.root),
               "GITHUB_APP_STORE_STATE_DIR": str(self.state)}
        self.env = mock.patch.dict(os.environ, env)
        self.env.start()
        self.dl = mock.patch.object(updates, "downloads_dir",
                                    return_value=self.downloads)
        self.dl.start()

    def tearDown(self):
        self.dl.stop()
        self.env.stop()
        self.tmp.cleanup()

    def test_version_from_download_record_and_filename(self):
        (self.downloads / "agent-guard-windows.exe").write_bytes(b"MZ")
        updates.register_download(
            "agent-guard",
            str(self.downloads / "agent-guard-windows.exe"), "0.2.3")
        state = updates.local_apps(["agent-guard"])["agent-guard"]
        self.assertEqual(state["version"], "0.2.3")
        self.assertFalse(state["installed"])
        self.assertEqual(
            updates.version_from_name("app-v1.2.3-windows.exe"), "1.2.3")

    def test_installed_without_record_still_detected(self):
        folder = self.root / "agent-guard"
        folder.mkdir(parents=True)
        exe = folder / "agent-guard-windows.exe"
        exe.write_bytes(b"MZ")
        os.chmod(exe, 0o755)
        state = updates.local_apps(["agent-guard"])["agent-guard"]
        self.assertTrue(state["installed"])
        self.assertEqual(state["path"], str(exe))

    def test_system_uninstall_version_matched_by_display_name(self):
        folder = self.root / "agent-guard"
        folder.mkdir(parents=True)
        exe = folder / "agent-guard-windows.exe"
        exe.write_bytes(b"MZ")
        os.chmod(exe, 0o755)
        entries = [("GitHubSoftwareStore-agent-guard", "AI安全门卫",
                    "0.2.4", str(folder))]
        with mock.patch.object(updates, "_windows_uninstall_entries",
                               return_value=entries):
            state = updates.local_apps(["agent-guard"])["agent-guard"]
        self.assertEqual(state["version"], "0.2.4")


class UpdateUiTest(unittest.TestCase):
    def test_ui_update_logic_tokens(self):
        html = webui.render_html(desktop=True)
        for token in ("unknownVer", "installedOnlineRepos",
                      "loadLocalApps().then",
                      "repos: installedOnlineRepos()",
                      "present ? extra(\"unknownVer\")"):
            self.assertIn(token, html)
        # the old 10-minute desktop cache that hid fresh releases is gone
        self.assertNotIn("cached 10 min", html)


if __name__ == "__main__":
    unittest.main()


class WindowsInstallerTest(unittest.TestCase):
    def test_setup_asset_beats_portable_exe(self):
        assets = [
            {"name": "github-app-store-windows.exe",
             "browser_download_url": "portable"},
            {"name": "github-app-store-windows-setup.exe",
             "browser_download_url": "setup"},
            {"name": "github-app-store-windows-setup.exe.sha256",
             "browser_download_url": "sha"},
        ]
        self.assertEqual(
            updates.pick_asset(assets, "Windows")["url"], "setup")
        self.assertEqual(
            updates.pick_app_asset(assets, "Windows")["url"], "setup")

    def test_installer_script_and_workflow(self):
        root = Path(__file__).resolve().parents[1]
        raw = (root / "installer" / "github-app-store.nsi").read_bytes()
        # UTF-8 BOM is required: without it makensis on a non-Chinese
        # Windows runner reads the script as ANSI and the Chinese
        # shortcut name comes out garbled.
        self.assertTrue(raw.startswith(b"\xef\xbb\xbf"))
        script = raw.decode("utf-8-sig")
        for token in ("RequestExecutionLevel user",
                      "$LOCALAPPDATA\\Programs\\GitHubSoftwareStore",
                      "CreateShortcut \"$DESKTOP",
                      "WriteUninstaller",
                      "CurrentVersion\\Uninstall\\GitHubSoftwareStore",
                      "MUI_LANGUAGE \"SimpChinese\""):
            self.assertIn(token, script)
        workflow = (root / ".github" / "workflows" /
                    "build-release.yml").read_text(encoding="utf-8")
        self.assertIn("github-app-store-windows-setup.exe", workflow)
        self.assertIn("choco install nsis", workflow)
        self.assertIn("makensis", workflow)
        self.assertIn("/INPUTCHARSET UTF8", workflow)
        self.assertIn("make_installer_bitmap.py", workflow)
