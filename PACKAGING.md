# 打包与下载 / Packaging

- 普通用户：到 Releases 下载 `github-app-store-windows.exe` / `-macos` / `-linux` 双击即用；或直接打开单文件 `index.html`（网页版，GitHub Pages 部署 `docs/index.html`）。
- 源码一键启动（Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux `./start-linux.sh`，无参数打开商店网页。
- 维护者：推 `v*` tag 触发 `.github/workflows/build-release.yml` 三系统 PyInstaller 打包并发布 Releases。

## 图形窗口

- 双击 exe（无参数）打开 tkinter 图形窗口，填字段点按钮即可用；Windows 打包带 `--windowed`，无黑框。
- 带参数运行（如 `github-app-store-windows.exe --help`）仍走原命令行，输出显示在控制台。
- 源码：双击 `start-windows.bat` / `start-mac.command` 或 `./start-linux.sh` 打开窗口；加参数则走命令行。
