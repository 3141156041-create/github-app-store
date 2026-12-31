# github-app-store（GitHub 软件商店）

> 🖥️ **图形窗口版**：下载 Releases 的 `github-app-store-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[简体中文](README.zh-CN.md) · [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用

- **免安装**：Releases 下载 `github-app-store-windows.exe` / `-macos` / `-linux` 双击即用；双击打开 简约式干净商店窗口；或用浏览器打开单文件 **`index.html`**（也可 GitHub Pages 部署 `docs/`）。
- **源码一键启动**（Python 3.10+）：双击 `start-windows.bat` / `start-mac.command`，或 `./start-linux.sh`，自动打开商店。
- 打包说明见 [PACKAGING.md](PACKAGING.md)。

**全 GitHub 软件商店**：我们 9 个开源软件**置顶**，下方**探索全 GitHub**——GitHub API 搜索收录所有公开软件（支持 `topic:ai language:python stars:>1000` 搜索语法）、**分类榜单**（热门总榜/AI/安全/效率/系统命令行/开发工具/游戏/影音/近30天新星）、按星标/Fork/更新排序、加载更多；任意软件都能看详情、**页内看代码**（GitHub API 文件浏览）、按 Windows/macOS/Linux **一键下载**最新 Release 对应安装包（智能匹配 exe/msi、dmg/pkg、AppImage/deb/rpm 等，跳过校验文件；无匹配包打开全部版本页，无 Release 下载源码 ZIP）。搜索结果缓存 10 分钟省 API 额度；未登录 GitHub 搜索约 10 次/分钟，限流会明确提示。**10 大语言**切换（阿拉伯文 RTL）。**商店自身在线更新**：窗口打开时自动查本仓库 GitHub Releases，商店自身（不是商店里的软件）有新版时横幅提示、一键下载对应系统包；侧边栏可手动检查商店自身更新，离线不影响打开。命令行：`github-app-store update`（`--check` 只检查）。

## 9 个软件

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
github-app-store list                            # 我们置顶 9 个
github-app-store charts                          # 分类榜单
github-app-store search --chart ai --limit 10    # AI 榜
github-app-store search 视频下载 language:python  # 搜全 GitHub
github-app-store show yt-dlp/yt-dlp              # 任意 owner/repo
github-app-store code yt-dlp/yt-dlp              # 看代码（可加路径读文件）
github-app-store download yt-dlp/yt-dlp          # 一键下最新版（自动识别系统）
github-app-store download agent-guard            # 自动识别系统下最新版
github-app-store download ai-wallet-guard --os windows --dry-run
github-app-store serve --port 8765              # 本地网页商店
github-app-store open                           # 打开 index.html
python -m github_app_store --lang ja list
```

零依赖。下载直达 GitHub Releases，代码在商店里就能公开查。赞助：https://afdian.com/a/musediary

## 版权与许可证

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)。MIT 许可证（见 `LICENSE`）；使用与分发
必须保留版权声明与水印（`MUSE-WM-f57d2a4b-86f2dc2a`），名称/图标不随 MIT 授权。详见
`NOTICE.md`；防篡改校验：`python pack_entry.py --verify-integrity`。
