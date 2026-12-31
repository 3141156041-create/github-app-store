# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-f57d2a4b-86f2dc2a
"""打包入口：双击（无参数）打开图形窗口；带参数走原命令行。

防闪退：Windows ``--windowed`` exe 没有控制台，启动时任何未捕获异常都会
静默退出、看起来像闪退。因此这里统一兜底：
- stdout/stderr 为 None（无黑框模式常见）时先补上，避免 print 直接崩；
- 启动/运行异常写入日志文件（exe 同目录 ``github-app-store.log``，
  写不了则退到用户目录/临时目录）；
- 弹窗告诉用户出错了、日志在哪，并打开在线商店作为可用兜底；
- ``--self-test`` 供打包流水线在发布前实测窗口能创建（不弹窗）。
"""
import datetime
import io
import os
import sys
import tempfile
import traceback

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))

# 代码保护：发布包内有加密载荷时先校验签名再解密加载（篡改拒绝启动）；
# 源码运行无载荷则跳过，走 src/ 正常导入。
try:
    import protected_loader as _protected_loader
    _protected_loader.install()
except ModuleNotFoundError:
    pass
except Exception as _protected_exc:
    try:
        with open(os.path.join(os.path.dirname(
                os.path.abspath(sys.argv[0])), "github-app-store.log"),
                "a", encoding="utf-8") as _f:
            _f.write("protected payload rejected: %s\n" % _protected_exc)
    except Exception:
        pass
    raise SystemExit(1)

APP_NAME = "GitHub 软件商店"
LOG_NAME = "github-app-store.log"
ONLINE_URL = "https://3141156041-create.github.io/github-app-store/"


def _base_dir():
    if getattr(sys, "frozen", False):  # PyInstaller 打包后的 exe 所在目录
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def _log_candidates():
    seen = []
    for d in (_base_dir(), os.path.expanduser("~"), tempfile.gettempdir()):
        if d and d not in seen:
            seen.append(d)
    return [os.path.join(d, LOG_NAME) for d in seen]


def write_log(text):
    """把文本追加到日志，返回实际写入的路径；全部失败返回 None。"""
    stamp = datetime.datetime.now().isoformat(timespec="seconds")
    for path in _log_candidates():
        try:
            with open(path, "a", encoding="utf-8", errors="replace") as f:
                f.write(f"[{stamp}] {text}\n")
            return path
        except Exception:
            continue
    return None


def ensure_streams():
    """无黑框 exe 的 sys.stdout/stderr/stdin 可能是 None，补成可用流。"""
    if getattr(sys, "stdout", None) is None:
        sys.stdout = io.StringIO()
    if getattr(sys, "stderr", None) is None:
        sys.stderr = io.StringIO()
    if getattr(sys, "stdin", None) is None:
        sys.stdin = io.StringIO("")


def show_error(message):
    """弹窗报错：优先 tkinter，其次 Windows 原生 MessageBox，最后打印。"""
    try:
        import tkinter as tk
        from tkinter import messagebox

        root = tk.Tk()
        root.withdraw()
        try:
            messagebox.showerror(APP_NAME, message, parent=root)
        finally:
            root.destroy()
        return True
    except Exception:
        pass
    if sys.platform.startswith("win"):
        try:
            import ctypes

            ctypes.windll.user32.MessageBoxW(0, message, APP_NAME, 0x10)  # MB_ICONERROR
            return True
        except Exception:
            pass
    try:
        print(message, file=sys.stderr)
    except Exception:
        pass
    return False


def _attach_console():
    """Windows 无黑框 exe 带参数运行时，临时打开控制台显示命令行输出。"""
    if not sys.platform.startswith("win"):
        return
    try:
        if sys.stdout is None:
            raise ValueError("no stdout")
        sys.stdout.write("")
        # StringIO 是 ensure_streams 补的假流，同样需要真控制台
        if isinstance(sys.stdout, io.StringIO):
            raise ValueError("placeholder stdout")
        return  # 已有可用控制台
    except Exception:
        pass
    try:
        import ctypes

        ctypes.windll.kernel32.AllocConsole()
        sys.stdout = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace")
        sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
    except Exception:
        ensure_streams()


def self_test():
    """打包流水线冒烟测试：商店页面能渲染并在本机服务（无需图形界面）。"""
    ensure_streams()
    from github_app_store.webui import self_test as web_self_test

    code = web_self_test()
    write_log("self-test ok: store page served")
    return code


def _fail(exc):
    tb = traceback.format_exc()
    log = write_log("启动失败:\n" + tb)
    # 先打开在线商店兜底，保证用户至少能用；再弹窗说明（弹窗在最前）
    try:
        import webbrowser

        webbrowser.open(ONLINE_URL)
    except Exception:
        pass
    show_error(
        "启动失败，已为你打开在线商店，可直接在浏览器使用。\n\n"
        f"错误：{type(exc).__name__}: {exc}\n"
        f"日志：{log or '（未能写入日志）'}\n"
        f"在线商店：{ONLINE_URL}"
    )
    return 1


def main(argv=None):
    ensure_streams()
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("--about", "--verify-integrity"):
        _attach_console()
        from github_app_store.provenance import about_text, verify_manifest
        print(about_text())
        if args[0] == "--verify-integrity":
            import os as _os
            _root = _os.path.dirname(_os.path.abspath(__file__))
            _ok, _problems = verify_manifest(_root)
            print("Integrity:", "OK" if _ok else "FAILED")
            for _p in _problems:
                print(" -", _p)
            return 0 if _ok else 1
        return 0
    if args == ["--self-test"]:
        try:
            return self_test()
        except BaseException:
            write_log("self-test FAILED:\n" + traceback.format_exc())
            traceback.print_exc()
            return 1
    try:
        if not args or args == ["--gui"]:
            from github_app_store.webui import main as gui_main

            return gui_main()
        if args == ["--tk"]:  # 旧 tkinter 窗口保留作兜底
            from github_app_store.gui import main as tk_main

            return tk_main()
        _attach_console()
        from github_app_store.cli import main as cli_main

        return cli_main(args)
    except SystemExit as exc:
        # 命令行模式下 argparse 的正常退出码原样返回；窗口模式不该走到这里
        if args and args not in (["--gui"], ["--tk"]):
            raise
        if exc.code in (0, None):
            return 0
        return _fail(exc)
    except BaseException as exc:  # noqa: BLE001 - 兜底防静默闪退
        return _fail(exc)


if __name__ == "__main__":
    raise SystemExit(main())
