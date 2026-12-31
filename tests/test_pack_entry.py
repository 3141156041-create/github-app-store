"""pack_entry 防闪退测试：无参数开窗口、异常写日志+弹窗、流为 None 不崩。"""
import importlib.util
import os
import sys
import unittest
from unittest import mock

ROOT = os.path.join(os.path.dirname(__file__), "..")
spec = importlib.util.spec_from_file_location(
    "pack_entry", os.path.join(ROOT, "pack_entry.py"))
pack_entry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack_entry)


class PackEntryTest(unittest.TestCase):
    def test_ensure_streams_replaces_none(self):
        old = sys.stdout, sys.stderr, sys.stdin
        try:
            sys.stdout = sys.stderr = sys.stdin = None
            pack_entry.ensure_streams()
            self.assertIsNotNone(sys.stdout)
            print("ok", file=sys.stdout)  # 不应崩
        finally:
            sys.stdout, sys.stderr, sys.stdin = old

    def test_write_log(self):
        with mock.patch.object(pack_entry, "_log_candidates",
                               return_value=[os.path.join(ROOT, "test-tmp.log")]):
            path = pack_entry.write_log("hello-flash-test")
            self.assertTrue(path and os.path.exists(path))
            with open(path, encoding="utf-8") as f:
                self.assertIn("hello-flash-test", f.read())
            os.remove(path)

    def test_gui_crash_logs_and_popups_not_silent(self):
        boom = RuntimeError("boom-window")
        with mock.patch.dict(sys.modules, {}), \
             mock.patch("github_app_store.webui.main", side_effect=boom), \
             mock.patch.object(pack_entry, "write_log",
                               return_value="/tmp/github-app-store.log") as log, \
             mock.patch.object(pack_entry, "show_error") as popup, \
             mock.patch("webbrowser.open") as browser:
            code = pack_entry.main([])
        self.assertEqual(code, 1)
        log.assert_called_once()
        self.assertIn("boom-window", log.call_args[0][0])
        popup.assert_called_once()
        self.assertIn("/tmp/github-app-store.log", popup.call_args[0][0])
        browser.assert_called_once_with(pack_entry.ONLINE_URL)

    def test_cli_args_still_work(self):
        self.assertEqual(pack_entry.main(["list"]), 0)

    def test_self_test_failure_returns_1_without_popup(self):
        with mock.patch.object(pack_entry, "self_test",
                               side_effect=RuntimeError("no tk")), \
             mock.patch.object(pack_entry, "write_log") as log, \
             mock.patch.object(pack_entry, "show_error") as popup:
            # main 里调的是模块级 self_test，需走 --self-test 分支的真实函数名
            code = pack_entry.main(["--self-test"])
        self.assertEqual(code, 1)
        log.assert_called()
        popup.assert_not_called()


if __name__ == "__main__":
    unittest.main()
