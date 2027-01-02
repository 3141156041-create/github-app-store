# GitHub Software Store

> 🖥️ **Windows installer**: download `github-app-store-windows-setup.exe` from Releases and run the setup wizard. Afterwards open **GitHub Software Store** from the desktop or Start menu; uninstall from Windows Settings. Source checkouts can still double-click `start-windows.bat` / `start-mac.command`.

[简体中文](README.zh-CN.md) · [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 Download & run

- **Sign in with your own GitHub account**: sidebar → "Sign in with GitHub", create a token on github.com (scopes pre-selected) and paste it back — never a password. Rate limits jump (core API 60/hour → 5000/hour); see My starred / My repositories and star apps from detail pages. The token is stored only on this computer and deleted on sign-out.

- **Windows installer**: download `github-app-store-windows-setup.exe` from **Releases** and install it (per-user, no administrator rights, desktop/Start-menu shortcuts, normal uninstall). macOS/Linux use `-macos` / `-linux`, or open the single-file **`index.html`** in a browser (also deployable via GitHub Pages from `docs/`).
- **Source one-click** (Python 3.10+): `start-windows.bat` / `start-mac.command` / `./start-linux.sh` — opens the store.
- Packaging notes: [PACKAGING.md](PACKAGING.md)

**An app store for all of GitHub**: our 15 open-source tools are **pinned** on top, and below them **Explore all GitHub** searches every public repo via the GitHub API (full search syntax: `topic:ai language:python stars:>1000`), with **category charts** (Top / AI / Security / Productivity / System-CLI / Dev tools / Games / Media / Rising-30d), sort by stars/forks/updated and load-more. Any app: details, **read source in-page** (GitHub API file browser), **one-click install**: the desktop store downloads the latest Release package and **installs it on this computer** (per-user programs folder, desktop / Start-menu shortcuts, open / update / uninstall from the store; real installer packages such as MSI/DMG are handed to the system installer) for Windows/macOS/Linux (smart asset matching for exe/msi, dmg/pkg, AppImage/deb/rpm, skipping checksums; no matching asset opens all releases, no release falls back to source ZIP). Search results are cached 10 minutes; unauthenticated GitHub search is ~10 req/min and rate limits are reported clearly. **10 languages** (中文/English/日本語/한국어/Español/Français/Deutsch/Português/Русский/العربية, RTL for Arabic). **Store self-update**: the window checks this repo's GitHub Releases on open — if a newer version of the store itself (not an app in the store) exists, a banner offers one-click download of your system's package; the sidebar button re-checks manually, and being offline never blocks opening. CLI: `github-app-store update` (`--check` = check only). **App update check**: the sidebar Updates page compares the version you downloaded with the latest release of all 16 pinned apps, badges apps with a newer version, and one-click Update / Update all downloads the new package and installs it over the old copy, keeping shortcuts. Checked automatically on open (10-minute cache); offline never blocks. CLI: `github-app-store updates`.

## The 15 apps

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

## Local CLI

```bash
github-app-store --lang en list                  # our pinned 15
github-app-store charts                          # category charts
github-app-store search --chart ai --limit 10    # AI chart
github-app-store search video downloader         # search all of GitHub
github-app-store show yt-dlp/yt-dlp              # any owner/repo
github-app-store code yt-dlp/yt-dlp              # browse/read code
github-app-store download yt-dlp/yt-dlp          # latest Release, auto-detect OS
github-app-store download agent-guard            # auto-detect OS, latest Release
github-app-store download ai-wallet-guard --os windows --dry-run
github-app-store login                           # sign in with your GitHub account
github-app-store whoami                          # current account
github-app-store starred                         # my starred repos
github-app-store my-repos                        # my own repos
github-app-store logout                          # sign out
github-app-store list --platform android        # Android apps only (apple/desktop too)
github-app-store star agent-guard               # tap-to-star (login; --unstar to undo)
github-app-store comments agent-guard            # reviews, auto-translated
github-app-store comments yt-dlp/yt-dlp --post "Great" --rating 5  # post (login)
github-app-store serve --port 8765              # local web store
github-app-store open                           # open index.html
github-app-store update                         # update the store itself (--check = check only)
python -m github_app_store --lang ja list       # without installing
```

Zero dependencies. Downloads come straight from GitHub Releases; source is public and auditable in the store itself. Sponsor: https://afdian.com/a/musediary

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-f57d2a4b-86f2dc2a`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
