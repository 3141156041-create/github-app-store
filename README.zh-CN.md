# github-app-store（GitHub 软件应用商店）

[简体中文](README.zh-CN.md) · [English](README.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用

- **免安装**：Releases 下载 `github-app-store-windows.exe` / `-macos` / `-linux` 双击即用；或直接用浏览器打开单文件 **`index.html`**（也可 GitHub Pages 部署 `docs/`）。
- **源码一键启动**（Python 3.10+）：双击 `start-windows.bat` / `start-mac.command`，或 `./start-linux.sh`，自动打开商店。
- 打包说明见 [PACKAGING.md](PACKAGING.md)。

**我们 9 个开源软件的应用商店**（github.com/3141156041-create）：卡片浏览、搜索、分类筛选、看详情、**页内看代码**（GitHub API 文件浏览）、按 Windows/macOS/Linux **一键下载**对应 Release（暂无 Release 时下载源码 ZIP）。星标/最新版实时从 GitHub API 加载，离线用内置目录。**10 大语言**切换（阿拉伯文 RTL）。

## 9 个软件

- **agent-skill-auditor** — AI技能安全审计：安装前查危险行为 / Audit AI skills for dangerous behaviour before installing · [repo](https://github.com/3141156041-create/agent-skill-auditor) · [releases](https://github.com/3141156041-create/agent-skill-auditor/releases)
- **agent-guard** — AI技能/MCP安装前门卫：体检打分放行拦截 / Gatekeeper for skills/MCP: score, allow, restrict or block · [repo](https://github.com/3141156041-create/agent-guard) · [releases](https://github.com/3141156041-create/agent-guard/releases)
- **agent-undo** — Agent保险丝：快照、危险命令拦截、一键撤销 / Safety fuse: snapshots, dangerous-command check, one-step undo · [repo](https://github.com/3141156041-create/agent-undo) · [releases](https://github.com/3141156041-create/agent-undo/releases)
- **ai-privacy-scrub** — 隐私脱敏：发给AI前先打码，答完一键还原 / Scrub private data before AI, restore placeholders after · [repo](https://github.com/3141156041-create/ai-privacy-scrub) · [releases](https://github.com/3141156041-create/ai-privacy-scrub/releases)
- **ai-wallet-guard** — AI钱包管家：记账、预算上限、超支提醒、省钱报告 / AI wallet: cost tracking, budgets, overspend alerts, savings · [repo](https://github.com/3141156041-create/ai-wallet-guard) · [releases](https://github.com/3141156041-create/ai-wallet-guard/releases)
- **local-llm-helper** — 一键部署本地大模型：按配置推荐25个模型 / One-click local LLM: 25 models matched to your hardware · [repo](https://github.com/3141156041-create/local-llm-helper) · [releases](https://github.com/3141156041-create/local-llm-helper/releases)
- **memory-vault** — 本地第二大脑：笔记导入、检索、带出处问答 / Local second brain: import notes, search, cited Q&A · [repo](https://github.com/3141156041-create/memory-vault) · [releases](https://github.com/3141156041-create/memory-vault/releases)
- **ai-anti-scam** — AI防骗助手：识别换脸语音诈骗，帮爸妈先停核实 / Anti-scam: spot face/voice-clone scams, help parents verify · [repo](https://github.com/3141156041-create/ai-anti-scam) · [releases](https://github.com/3141156041-create/ai-anti-scam/releases)
- **hackintosh-helper** — 一键黑苹果适配：硬件检测、兼容判断、安装向导 / Hackintosh helper: hardware check, compatibility, install wizard · [repo](https://github.com/3141156041-create/hackintosh-helper) · [releases](https://github.com/3141156041-create/hackintosh-helper/releases)

## 本地命令

```bash
github-app-store list
github-app-store show agent-guard
github-app-store download agent-guard            # 自动识别系统下最新版
github-app-store download ai-wallet-guard --os windows --dry-run
github-app-store serve --port 8765              # 本地网页商店
github-app-store open                           # 打开 index.html
python -m github_app_store --lang ja list
```

零依赖。下载直达 GitHub Releases，代码在商店里就能公开查。赞助：https://afdian.com/a/musediary
