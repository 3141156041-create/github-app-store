# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""Install-to-local tests: portable copy, archive extract, shortcuts,
update-in-place, uninstall, installer packages handed to the system."""
import json
import os
import sys
import tempfile
import unittest
import urllib.request
import zipfile
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from github_app_store import updates, webui  # noqa: E402


class InstallerTest(unittest.TestCase):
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
        # never touch the real desktop / start menu in tests
        self.shortcuts = mock.patch.object(
            updates, "_create_shortcuts",
            side_effect=lambda name, target, workdir, system:
            [str(Path(self.tmp.name) / f"{name}.lnk")])
        self.shortcuts.start()

    def tearDown(self):
        self.shortcuts.stop()
        self.env.stop()
        self.tmp.cleanup()

    def _package(self, name, data=b"MZ-fake-exe"):
        path = self.downloads / name
        path.write_bytes(data)
        return path

    def test_portable_exe_installs_locally_with_shortcut(self):
        pkg = self._package("agent-guard-windows.exe")
        result = updates.install_package(
            "agent-guard", "AI安全门卫", pkg, version="0.2.4",
            system="Windows")
        self.assertTrue(result["installed"])
        installed = Path(result["path"])
        self.assertTrue(installed.is_file())
        self.assertIn(str(self.root), str(installed))
        self.assertEqual(installed.read_bytes(), b"MZ-fake-exe")
        self.assertTrue(result["shortcuts"])
        rec = updates.find_installed("agent-guard")
        self.assertEqual(rec["version"], "0.2.4")
        state = updates.local_apps(["agent-guard"])["agent-guard"]
        self.assertTrue(state["installed"])
        self.assertEqual(state["path"], result["path"])

    def test_update_replaces_installed_copy(self):
        updates.install_package("agent-guard", "AI安全门卫",
                                self._package("agent-guard-windows.exe",
                                              b"old"),
                                version="0.2.3", system="Windows")
        result = updates.install_package(
            "agent-guard", "AI安全门卫",
            self._package("agent-guard-windows.exe", b"new-version"),
            version="0.2.4", system="Windows")
        self.assertEqual(Path(result["path"]).read_bytes(), b"new-version")
        self.assertEqual(updates.find_installed("agent-guard")["version"],
                         "0.2.4")

    def test_zip_package_extracted_and_main_exe_found(self):
        pkg = self.downloads / "win-optimizer-windows.zip"
        with zipfile.ZipFile(pkg, "w") as zf:
            zf.writestr("win-optimizer/win-optimizer.exe", b"MZ-opt")
            zf.writestr("win-optimizer/readme.txt", "hi")
            zf.writestr("win-optimizer/uninstall.exe", b"MZ-un")
        result = updates.install_package(
            "win-optimizer", "Windows深度优化", pkg, version="0.2.3",
            system="Windows")
        self.assertTrue(result["installed"])
        self.assertTrue(result["path"].endswith("win-optimizer.exe"))
        self.assertTrue(Path(result["path"]).is_file())

    def test_zip_slip_rejected(self):
        pkg = self.downloads / "evil-windows.zip"
        with zipfile.ZipFile(pkg, "w") as zf:
            zf.writestr("../evil.exe", b"MZ")
        with self.assertRaises(ValueError):
            updates.install_package("evil", "Evil", pkg, system="Windows")
        self.assertFalse((Path(self.tmp.name) / "evil.exe").exists())
        self.assertIsNone(updates.find_installed("evil"))

    def test_installer_packages_go_to_system_installer(self):
        for name in ("app-setup.exe", "app-installer.exe", "app.msi",
                     "app.dmg", "app.deb"):
            pkg = self._package(name)
            with mock.patch.object(updates, "open_path",
                                   return_value=True) as opened:
                result = updates.install_package(
                    "some/app", "Some App", pkg, system="Windows")
            self.assertTrue(result["installer_launched"], name)
            self.assertFalse(result["installed"], name)
            opened.assert_called_once()
        self.assertIsNone(updates.find_installed("some/app"))

    def test_uninstall_removes_files_shortcuts_and_record(self):
        result = updates.install_package(
            "agent-guard", "AI安全门卫",
            self._package("agent-guard-windows.exe"),
            version="0.2.4", system="Windows")
        shortcut = Path(result["shortcuts"][0])
        shortcut.write_text("link")
        out = updates.uninstall_app("agent-guard", system="Windows")
        self.assertTrue(out["ok"])
        self.assertFalse(Path(result["install_dir"]).exists())
        self.assertFalse(shortcut.exists())
        self.assertIsNone(updates.find_installed("agent-guard"))
        self.assertFalse(updates.uninstall_app("agent-guard")["ok"])

    def test_online_repo_key_and_open_prefers_installed(self):
        result = updates.install_package(
            "owner/cool-app", "Cool App",
            self._package("cool-app-windows.exe"),
            version="1.0", system="Windows")
        self.assertIn("owner-cool-app", result["install_dir"])
        with mock.patch.object(updates, "open_path",
                               return_value=True) as opened:
            out = updates.open_app("owner/cool-app")
        self.assertTrue(out["ok"])
        opened.assert_called_once_with(result["path"])
        # online installs show up in local state even when not pinned
        state = updates.local_apps([])
        self.assertTrue(state["owner/cool-app"]["installed"])

    def test_install_root_windows_is_per_user_programs(self):
        with mock.patch.dict(os.environ,
                             {"LOCALAPPDATA": r"C:\Users\me\AppData\Local"}):
            os.environ.pop("GITHUB_APP_STORE_INSTALL_ROOT", None)
            root = updates.install_root("Windows")
        self.assertTrue(str(root).endswith(
            os.path.join("Programs", "GitHubSoftwareStore")))


class InstallEndpointsTest(unittest.TestCase):
    def _post(self, base, path, payload):
        req = urllib.request.Request(
            base + path, data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read())

    def test_install_downloaded_and_uninstall_endpoints(self):
        srv = webui.make_server()
        import threading
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            installed = {"ok": True, "installed": True,
                         "path": "/tmp/x/agent-guard.exe"}
            with mock.patch.object(updates, "find_local_app",
                                   return_value="/tmp/agent-guard.exe"), \
                    mock.patch.object(updates, "install_package",
                                      return_value=installed) as inst:
                out = self._post(base, "/api/install-downloaded",
                                 {"id": "agent-guard", "name": "AI安全门卫"})
            self.assertTrue(out["installed"])
            inst.assert_called_once()
            with mock.patch.object(updates, "uninstall_app",
                                   return_value={"ok": True}) as un:
                out = self._post(base, "/api/uninstall-app",
                                 {"id": "owner/cool-app"})
            self.assertTrue(out["ok"])
            un.assert_called_once_with("owner/cool-app")
            with mock.patch.object(updates, "download_and_install",
                                   return_value={"ok": True,
                                                 "installed": True}) as di:
                out = self._post(base, "/api/install-repo",
                                 {"repo": "owner/cool-app", "name": "Cool"})
            self.assertTrue(out["installed"])
            self.assertEqual(di.call_args[0][:3],
                             ("owner/cool-app", "owner/cool-app", "Cool"))
        finally:
            srv.shutdown()
            srv.server_close()

    def test_html_has_install_buttons(self):
        html = webui.render_html(desktop=True)
        for token in ("installBtn", "uninstallApp", "/api/install-repo",
                      "/api/install-downloaded", "/api/uninstall-app",
                      "已安装到本地", "isInstalled"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
