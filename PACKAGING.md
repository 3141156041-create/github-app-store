# 打包与下载 / Packaging

- 普通用户：到 Releases 下载 `github-app-store-windows.exe` / `-macos` / `-linux` 双击即用；或直接打开单文件 `index.html`（网页版，GitHub Pages 部署 `docs/index.html`）。
- 源码一键启动（Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux `./start-linux.sh`，无参数打开商店网页。
- 维护者：推 `v*` tag 触发 `.github/workflows/build-release.yml` 三系统 PyInstaller 打包并发布 Releases。

## 图形窗口

- 双击 exe（无参数）打开干净简约的商店窗口（Mac App Store 式：浅色侧边栏、应用列表、获取按钮；网页技术渲染，Edge/Chrome 应用窗口模式，无地址栏）；Windows 打包带 `--windowed`，无黑框。旧 tkinter 窗口保留：`github-app-store --tk`。
- 带参数运行（如 `github-app-store-windows.exe --help`）仍走原命令行，输出显示在控制台。
- 源码：双击 `start-windows.bat` / `start-mac.command` 或 `./start-linux.sh` 打开窗口；加参数则走命令行。

## 新版商店窗口（Mac App Store 式）

- 双击打开：左侧边栏（发现/榜单/分类/在线商店）+ 卡片列表（图标、简介、详情、获取）+ 详情页（下载最新版/看代码/打开仓库/全部版本）；顶部可搜索全 GitHub。
- 启动只读本地目录、不联网，不会因网络闪退；搜索/榜单/下载后台运行，失败弹窗说明。
- 若双击闪退：先确认下的是最新版（旧命令行版双击会打印帮助后立刻退出，看起来像闪退）；新版异常会弹窗并在 exe 同目录写 `github-app-store.log`，同时打开在线商店兜底。
- 打包流水线发布前自动跑 `--self-test` 真创建窗口，失败不发布。
