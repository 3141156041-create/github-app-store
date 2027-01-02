# 打包与下载 / Packaging

- 普通用户：Windows 到 Releases 下载 `github-app-store-windows-setup.exe` 并按向导安装，之后从桌面/开始菜单打开；macOS/Linux 下载 `-macos` / `-linux`；或直接打开单文件 `index.html`（网页版，GitHub Pages 部署 `docs/index.html`）。
- 源码一键启动（Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux `./start-linux.sh`，无参数打开商店网页。
- 维护者：推 `v*` tag 触发 `.github/workflows/build-release.yml` 三系统 PyInstaller 打包并发布 Releases。

## 图形窗口

- Windows 安装后双击桌面/开始菜单「GitHub 软件商店」打开干净简约的商店窗口（简约式：浅色侧边栏、应用列表、获取按钮；网页技术渲染，Edge/Chrome 应用窗口模式，无地址栏）；Windows 程序带 `--windowed`，无黑框。旧 tkinter 窗口保留：`github-app-store --tk`。
- 带参数运行（如安装目录中的 `github-app-store.exe --help`）仍走原命令行，输出显示在控制台。
- 源码：双击 `start-windows.bat` / `start-mac.command` 或 `./start-linux.sh` 打开窗口；加参数则走命令行。

## 新版商店窗口（简约式）

- 双击打开：左侧边栏（发现/榜单/分类/在线商店）+ 卡片列表（图标、简介、详情、获取）+ 详情页（下载最新版/看代码/打开仓库/全部版本）；顶部可搜索全 GitHub。
- 启动只读本地目录、不联网，不会因网络闪退；搜索/榜单/下载后台运行，失败弹窗说明。
- 若双击闪退：先确认下的是最新版（旧命令行版双击会打印帮助后立刻退出，看起来像闪退）；新版异常会弹窗并在 exe 同目录写 `github-app-store.log`，同时打开在线商店兜底。
- 打包流水线发布前自动跑 `--self-test` 真创建窗口，失败不发布。
- 商店自身在线更新：窗口打开时自动查本仓库 GitHub Releases，商店自身（不是商店里的软件）有新版时横幅提示、一键下载对应系统包（Windows 为 `github-app-store-windows-setup.exe` 安装包并直接打开安装向导 / `-macos.zip` / `-linux`）到「下载」文件夹，不静默替换正在运行的程序；侧边栏「检查商店自身更新」可手动检查，离线不影响打开。命令行 `github-app-store update`（`--check` 只检查）。Windows 打包带 `--windowed --icon assets/icon.ico`；侧边栏品牌区嵌入新图标。

## 代码保护（混淆 / 加密打包 / 签名校验）

发布包（Releases 的 exe 等）不含源码：CI 打包前运行
`python tools/protect_build.py build`，把业务代码去注释/文档字符串、
字节码优化编译、抹除源码路径与行号后逐模块加密（随机 nonce、
encrypt-then-MAC），生成带 HMAC 签名的 `payload.bin` + `manifest.json`，
PyInstaller 以 `--exclude-module` 排除源码包、只把加密载荷打进发布包。
启动时 `protected_loader.py` 先校验签名与每模块哈希，通过才在内存中
解密加载；载荷被篡改会拒绝启动并写日志。本地验证：
`python tools/protect_build.py build && python tools/protect_build.py verify`。

边界（说实话）：这是提高逆向门槛的保护，不是 DRM——密钥随程序分发，
有决心的逆向者仍可提取；源码仓库本身公开（MIT），保护对象是发布包
不被直接解包抄走、以及防篡改冒充。更强一层是操作系统代码签名
（Windows Authenticode / macOS 公证），需要购买开发者证书后在 CI
配置签名密钥启用；未配置前发布包附 `.sha256` 校验文件供核对真伪。

## Windows 安装包

- Release 的 Windows 资产是 `github-app-store-windows-setup.exe`（NSIS 中文安装向导），不是免安装便携版。
- CI 先用 PyInstaller 构建并自测商店程序，再用 `installer/github-app-store.nsi` 把它打进安装包；安装包只发布 setup，不再发布便携 `github-app-store-windows.exe`。
- 默认安装到 `%LOCALAPPDATA%\Programs\GitHubSoftwareStore`，当前用户安装、无需管理员权限；创建桌面与开始菜单快捷方式，登记到 Windows「设置 → 应用」，可正常卸载。
- 升级可直接运行新版 setup 覆盖安装；商店开着时安装器会先把旧程序改名避开，避免覆盖失败。
