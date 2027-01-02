# GitHub 软件商店

> 🖥️ **Windows 安装版**：下载 Releases 的 `github-app-store-windows-setup.exe`，双击按向导安装；安装后从桌面或开始菜单打开「GitHub 软件商店」，可在 Windows「设置 → 应用」中卸载。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[简体中文](README.zh-CN.md) · [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用

- **商店内一键安装到本地**：桌面版商店点「安装」，软件会装到本机程序目录并创建桌面/开始菜单快捷方式，可在商店里打开、更新、卸载；MSI/DMG 等真安装包会打开系统安装程序。
- **登录自己的 GitHub 账号**：侧边栏点「使用 GitHub 登录」，按提示在 GitHub 官网创建令牌粘贴回来即可（永远不要密码）。登录后搜索/榜单限流大幅放宽（核心接口 60 次/小时 → 5000 次/小时），可看「我的收藏」「我的仓库」，详情页可收藏软件；令牌只存在本机，退出即删。
- **按系统分类**：全部 / 安卓软件 / 苹果软件（iPhone·iPad·Mac）/ 电脑软件（Windows·Mac·Linux），发现页、榜单、搜索都可切换；每个应用带系统标签。
- **点星**：每个应用行和详情页都有「☆ 点星」（在线应用带星数），登录 GitHub 后一点即星、再点取消，已点星的显示 ★。
- **所有应用都能评论**：详情页可打分写评论（登录 GitHub 后发表），评论不管什么国家的语言，都会自动翻译成你选择的语言，可切换查看原文。评论公开保存在商店仓库的 Issues 里。
- **商店本身 Windows 安装版**：Releases 下载 `github-app-store-windows-setup.exe` 安装到本机（当前用户目录、无需管理员权限，创建桌面/开始菜单快捷方式，可正常卸载），以后从快捷方式打开，不用每次运行安装包；macOS/Linux 下载 `-macos` / `-linux`；或用浏览器打开单文件 **`index.html`**（也可 GitHub Pages 部署 `docs/`）。
- **源码一键启动**（Python 3.10+）：双击 `start-windows.bat` / `start-mac.command`，或 `./start-linux.sh`，自动打开商店。
- 打包说明见 [PACKAGING.md](PACKAGING.md)。

**全 GitHub 软件商店**：我们 15 个开源软件**置顶**，下方**探索全 GitHub**——GitHub API 搜索收录所有公开软件（支持 `topic:ai language:python stars:>1000` 搜索语法）、**分类榜单**（热门总榜/AI/安全/效率/系统命令行/开发工具/游戏/影音/近30天新星）、按星标/Fork/更新排序、加载更多；任意软件都能看详情、**页内看代码**（GitHub API 文件浏览）、按 Windows/macOS/Linux **一键下载**最新 Release 对应安装包（智能匹配 exe/msi、dmg/pkg、AppImage/deb/rpm 等，跳过校验文件；无匹配包打开全部版本页，无 Release 下载源码 ZIP）。搜索结果缓存 10 分钟省 API 额度；未登录 GitHub 搜索约 10 次/分钟，限流会明确提示。**10 大语言**切换（阿拉伯文 RTL）。**商店自身在线更新**：窗口打开时自动查本仓库 GitHub Releases，商店自身（不是商店里的软件）有新版时横幅提示、一键下载对应系统包；侧边栏可手动检查商店自身更新，离线不影响打开。命令行：`github-app-store update`（`--check` 只检查）。**软件更新检查**：侧边栏「软件更新」自动对比你已下载版本与 16 个置顶软件的最新版，有新版显示徽标、一键「更新」/「全部更新」下载新版安装包到「下载」文件夹，运行即可替换旧版；打开商店时自动检查（缓存 10 分钟），离线不影响使用。命令行：`github-app-store updates` 查全部置顶软件最新版。

## 15 个软件

- **github-app-store** — GitHub 软件商店：全部软件置顶、全站搜索、一键下载 / GitHub Software Store: all our apps pinned, search everything, one-click download · [repo](https://github.com/3141156041-create/github-app-store) · [releases](https://github.com/3141156041-create/github-app-store/releases)
- **local-ai-studio** — 本地AI工具箱：39个工具，剪辑绘画漫剧，越用越聪明 / Local AI studio: 39 tools for editing, painting and comic drama, evolves with use · [repo](https://github.com/3141156041-create/local-ai-studio) · [releases](https://github.com/3141156041-create/local-ai-studio/releases)
- **ai-sheet-maker** — AI表格工坊：一句话生成Excel，27模板，可编辑可上传修改 / AI Sheet Maker: one sentence to an Excel sheet, 27 templates, editable, upload & edit · [repo](https://github.com/3141156041-create/ai-sheet-maker) · [releases](https://github.com/3141156041-create/ai-sheet-maker/releases)
- **social-radar** — 全球社交雷达：313平台论坛，用户名/邮箱/手机号公开搜索出报告 / Social Radar: 313 platforms & forums, username/email/phone public search with reports · [repo](https://github.com/3141156041-create/social-radar) · [releases](https://github.com/3141156041-create/social-radar/releases)
- **win-optimizer** — Windows深度优化：流氓软件卸载、顽固文件强制删除、清理优化 / Win Optimizer: remove bundled junkware, force-delete stubborn files, clean & tune Windows · [repo](https://github.com/3141156041-create/win-optimizer) · [releases](https://github.com/3141156041-create/win-optimizer/releases)
- **sign-guard** — 签名管家：文件签名、签名校验、证书管理，离线零依赖 / Sign Guard: file signing, signature verification and certificates, offline · [repo](https://github.com/3141156041-create/sign-guard) · [releases](https://github.com/3141156041-create/sign-guard/releases)
- **agent-skill-auditor** — AI技能安全审计：安装前查危险行为 / Audit AI skills for dangerous behaviour before installing · [repo](https://github.com/3141156041-create/agent-skill-auditor) · [releases](https://github.com/3141156041-create/agent-skill-auditor/releases)
- **agent-guard** — AI技能/MCP安装前门卫：体检打分放行拦截 / Gatekeeper for skills/MCP: score, allow, restrict or block · [repo](https://github.com/3141156041-create/agent-guard) · [releases](https://github.com/3141156041-create/agent-guard/releases)
- **agent-undo** — Agent保险丝：快照、危险命令拦截、一键撤销 / Safety fuse: snapshots, dangerous-command check, one-step undo · [repo](https://github.com/3141156041-create/agent-undo) · [releases](https://github.com/3141156041-create/agent-undo/releases)
- **ai-privacy-scrub** — 隐私脱敏：发给AI前先打码，答完一键还原 / Scrub private data before AI, restore placeholders after · [repo](https://github.com/3141156041-create/ai-privacy-scrub) · [releases](https://github.com/3141156041-create/ai-privacy-scrub/releases)
- **ai-wallet-guard** — AI钱包管家：记账、预算上限、超支提醒、省钱报告 / AI wallet: cost tracking, budgets, overspend alerts, savings · [repo](https://github.com/3141156041-create/ai-wallet-guard) · [releases](https://github.com/3141156041-create/ai-wallet-guard/releases)
- **local-llm-helper** — 一键部署本地大模型：按配置推荐25个模型 / One-click local LLM: 25 models matched to your hardware · [repo](https://github.com/3141156041-create/local-llm-helper) · [releases](https://github.com/3141156041-create/local-llm-helper/releases)
- **memory-vault** — 本地第二大脑：笔记导入、检索、带出处问答 / Local second brain: import notes, search, cited Q&A · [repo](https://github.com/3141156041-create/memory-vault) · [releases](https://github.com/3141156041-create/memory-vault/releases)
- **ai-anti-scam** — AI防骗助手：识别换脸语音诈骗，帮爸妈先停核实 / Anti-scam: spot face/voice-clone scams, help parents verify · [repo](https://github.com/3141156041-create/ai-anti-scam) · [releases](https://github.com/3141156041-create/ai-anti-scam/releases)
- **hackintosh-helper** — 一键兼容适配：硬件检测、兼容判断、安装向导 / Hackintosh helper: hardware check, compatibility, install wizard · [repo](https://github.com/3141156041-create/hackintosh-helper) · [releases](https://github.com/3141156041-create/hackintosh-helper/releases)

## 本地命令

```bash
github-app-store list                            # 我们置顶 15 个
github-app-store charts                          # 分类榜单
github-app-store search --chart ai --limit 10    # AI 榜
github-app-store search 视频下载 language:python  # 搜全 GitHub
github-app-store show yt-dlp/yt-dlp              # 任意 owner/repo
github-app-store code yt-dlp/yt-dlp              # 看代码（可加路径读文件）
github-app-store download yt-dlp/yt-dlp          # 一键下最新版（自动识别系统）
github-app-store download agent-guard            # 自动识别系统下最新版
github-app-store download ai-wallet-guard --os windows --dry-run
github-app-store login                           # 登录自己的 GitHub 账号
github-app-store whoami                          # 看当前登录账号
github-app-store starred                         # 我的收藏
github-app-store my-repos                        # 我的仓库
github-app-store logout                          # 退出登录
github-app-store list --platform android        # 只看安卓软件（apple/desktop 同理）
github-app-store star agent-guard               # 点星（需登录，--unstar 取消）
github-app-store comments agent-guard            # 看评论（自动翻译）
github-app-store comments yt-dlp/yt-dlp --post "很好用" --rating 5  # 发评论（需登录）
github-app-store serve --port 8765              # 本地网页商店
github-app-store open                           # 打开 index.html
python -m github_app_store --lang ja list
```

零依赖。下载直达 GitHub Releases，代码在商店里就能公开查。赞助：https://afdian.com/a/musediary

## 版权与许可证

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)。MIT 许可证（见 `LICENSE`）；使用与分发
必须保留版权声明与水印（`MUSE-WM-f57d2a4b-86f2dc2a`），名称/图标不随 MIT 授权。详见
`NOTICE.md`；防篡改校验：`python pack_entry.py --verify-integrity`。
