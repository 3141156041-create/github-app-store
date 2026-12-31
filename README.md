# github-app-store

[简体中文](README.zh-CN.md) · [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 Download & run

- **No-install**: download `github-app-store-windows.exe` / `-macos` / `-linux` from **Releases**, or just open the single-file **`index.html`** in a browser (also deployable via GitHub Pages from `docs/`).
- **Source one-click** (Python 3.10+): `start-windows.bat` / `start-mac.command` / `./start-linux.sh` — opens the store.
- Packaging notes: [PACKAGING.md](PACKAGING.md)

**An app store for our 9 open-source tools** (github.com/3141156041-create): browse cards, search and filter by category, open details, **read the source code in-page** (GitHub API file browser), and **one-click download** the right Release asset for Windows/macOS/Linux (falls back to source ZIP when a repo has no release yet). Stars/latest version load live from the GitHub API; offline it uses the built-in catalog. **10 languages** with a switcher (中文/English/日本語/한국어/Español/Français/Deutsch/Português/Русский/العربية, RTL for Arabic).

## The 9 apps

- **agent-skill-auditor** — AI技能安全审计：安装前查危险行为 / Audit AI skills for dangerous behaviour before installing · [repo](https://github.com/3141156041-create/agent-skill-auditor) · [releases](https://github.com/3141156041-create/agent-skill-auditor/releases)
- **agent-guard** — AI技能/MCP安装前门卫：体检打分放行拦截 / Gatekeeper for skills/MCP: score, allow, restrict or block · [repo](https://github.com/3141156041-create/agent-guard) · [releases](https://github.com/3141156041-create/agent-guard/releases)
- **agent-undo** — Agent保险丝：快照、危险命令拦截、一键撤销 / Safety fuse: snapshots, dangerous-command check, one-step undo · [repo](https://github.com/3141156041-create/agent-undo) · [releases](https://github.com/3141156041-create/agent-undo/releases)
- **ai-privacy-scrub** — 隐私脱敏：发给AI前先打码，答完一键还原 / Scrub private data before AI, restore placeholders after · [repo](https://github.com/3141156041-create/ai-privacy-scrub) · [releases](https://github.com/3141156041-create/ai-privacy-scrub/releases)
- **ai-wallet-guard** — AI钱包管家：记账、预算上限、超支提醒、省钱报告 / AI wallet: cost tracking, budgets, overspend alerts, savings · [repo](https://github.com/3141156041-create/ai-wallet-guard) · [releases](https://github.com/3141156041-create/ai-wallet-guard/releases)
- **local-llm-helper** — 一键部署本地大模型：按配置推荐25个模型 / One-click local LLM: 25 models matched to your hardware · [repo](https://github.com/3141156041-create/local-llm-helper) · [releases](https://github.com/3141156041-create/local-llm-helper/releases)
- **memory-vault** — 本地第二大脑：笔记导入、检索、带出处问答 / Local second brain: import notes, search, cited Q&A · [repo](https://github.com/3141156041-create/memory-vault) · [releases](https://github.com/3141156041-create/memory-vault/releases)
- **ai-anti-scam** — AI防骗助手：识别换脸语音诈骗，帮爸妈先停核实 / Anti-scam: spot face/voice-clone scams, help parents verify · [repo](https://github.com/3141156041-create/ai-anti-scam) · [releases](https://github.com/3141156041-create/ai-anti-scam/releases)
- **hackintosh-helper** — 一键黑苹果适配：硬件检测、兼容判断、安装向导 / Hackintosh helper: hardware check, compatibility, install wizard · [repo](https://github.com/3141156041-create/hackintosh-helper) · [releases](https://github.com/3141156041-create/hackintosh-helper/releases)

## Local CLI

```bash
github-app-store --lang en list
github-app-store show agent-guard
github-app-store download agent-guard            # auto-detect OS, latest Release
github-app-store download ai-wallet-guard --os windows --dry-run
github-app-store serve --port 8765              # local web store
github-app-store open                           # open index.html
python -m github_app_store --lang ja list       # without installing
```

Zero dependencies. Downloads come straight from GitHub Releases; source is public and auditable in the store itself. Sponsor: https://afdian.com/a/musediary
