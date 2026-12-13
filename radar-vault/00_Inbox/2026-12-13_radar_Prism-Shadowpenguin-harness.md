---
type: rss-capture
created: 2026-12-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/Prism-Shadow/penguin-harness
---

# Prism-Shadow/penguin-harness

> Nguồn: https://github.com/Prism-Shadow/penguin-harness

🐧 Self-Evolving Harness OS for RSI 
https://penguin.ooo/ 

PenguinHarness 
Self-Evolving Harness OS for RSI 
The unified self-evolving foundation for agent apps, dozens of times cheaper. 

English | 简体中文 
https://github.com/user-attachments/assets/dd5a9885-9e2e-4219-bf0a-534856528e71 
Why PenguinHarness? 
PenguinHarness is a Harness OS: your agent apps run on one base that shares model tokens and Agent Memory, and they improve themselves while the model stays fixed, in a desktop app, a Web App, a CLI and an SDK. 
🧩 Harness OS : Manage many agent apps on one base that schedules model tokens and Agent Memory for all of them. 

🔁 Self-evolving : 20+ RSI algorithms out of the box tune an agent from one sentence for under US$2, on a harness dozens of times cheaper to run. 

✨ One sentence, one app : Describe an agent app and it lands in your App Center, then hot-reloads as you ask for changes. 

Features 

| Feature | What it does | Docs |
|---|---|---|
| Browser automation | Agents drive the desktop app's built-in browser or your own Chrome, reading pages as text. | Built-in Browser |
| Computer use | Agents work in the computer's desktop apps: they read windows, click, type and take screenshots. | Computer Use |
| App Center | Every agent app opens from one grid of tiles, which you arrange into folders. | The App Center |
| Apps from one sentence | An agent builds the app you describe; each change reloads it at once and is kept as a version you can restore. | Workbenches |
| Plugin market | Install and share plugins of Skills, hook packages, MCP servers and apps. | Skills & Plugins |
| Self-Evolution Workbench | An Optimizer and parallel Evaluators improve an agent on Benchmarks and keep a version only when it scores higher. | Self-Evolution Workbench |
| RSI algorithms | 20+ self-evolution algorithms, such as OPRO, APE and ACE, improve an agent's prompts, Skills, tools and hooks while the model stays fixed. | Self-Improvement |
| Goal mode | Give an agent an objective, and it keeps working round after round until the goal is done, blocked or out of budget. | Goal Mode |
| Company mode | A Project's agents run as a company for weeks, on a calendar, a ticket board and channels, with you on its board. | Company Mode |
| Remote machines | Connect other machines; their agents and conversations sit beside the local ones and run there. | Agents on machines |
| Memory | Agents keep what they learn across conversations; you can view, edit, export and import it. | Memory |
| Vault | API keys and other variables reach an agent's commands; the model sees only their names. | Vault |
| Tools and MCP | A deliberately small built-in toolset, approval modes and MCP servers. | Tools & Approval |
| Agent Sandbox | Confines an agent's commands, hooks, MCP servers and file tools to a file and network policy. | Sandbox |
| Scheduled tasks | Send a prompt to an agent at a set time, once or on a repeating period. | Scheduled tasks |
| Chat-app bots | Connect a conversation to a bot on Feishu, Telegram, QQ or WeChat. | Remote control |
| Models | 1000+ models from the built-in provider catalog and custom OpenAI-protocol endpoints, chosen per conversation. | Models & Providers |
| Cost Center | Tokens, costs and failed requests by agent, model and time range. | Cost Center |
| Agent API | A program talks to an agent over HTTP and reads the run as an AMSP stream. | Agent API |
| SDK and CLI | Embed the engine with @prismshadow/penguin-core , or run tasks from the penguin command. | SDK , CLI | 
Browser automation 
Agents drive the desktop app's built-in browser or your own Chrome (through the PenguinHarness Browser extension), reading pages as text so each step costs few tokens . ( Tutorial ) 

App Center and plugin market 
Every agent app lives in one App Center , and the plugin market installs and shares apps, Skills and hooks. ( Docs ) 

Self-Evolution Workbench 
An Optimizer and parallel Evaluators improve an agent's prompts and Skills on Benchmarks and keep a version only when it scores higher . ( Docs ) 

Dozens of times cheaper 
Best accuracy on complex data analysis at 1/70 of Claude Code's cost , and a tie with OpenAI Codex on coding at 1/58 of its cost . 
Supported Models 
These are the model families we focus on supporting. The app's Models page lists every variant and provider; custom OpenAI-protocol endpoints cover 1000+ more. 

| Model | Providers |
|---|---|
| GPT 6.2 | OpenAI, OpenRouter |
| Claude 5.5 | Anthropic, OpenRouter, OpenCode Go |
| Gemini 4 | Google Gemini, OpenRouter, Penguin Go, OpenCode Go |
| Grok 4.7 | OpenRouter, OpenCode Go |
| Qwen 4 Max | TokenDance, JellyToken, OpenCode Go |
| DeepSeek V4.1 | DeepSeek, OpenRouter, Fireworks AI, SiliconFlow, Atlas Cloud, Runcrate, JellyToken, TokenDance, Penguin Go, OpenCode Go, Qwen Token Plan, Qwen Pay-As-You-Go, ModelScope |
| Kimi K3.1 | Moonshot AI, OpenRouter, TokenDance, OpenCode Go |
| GLM 5.4 | Z.AI , OpenRouter, TokenDance, Qwen Pay-As-You-Go |
| MiniMax M4 | MiniMax, OpenRouter, TokenDance, Qwen Pay-As-You-Go |
| Hy4 | OpenRouter, TokenDance, OpenCode Go, SiliconFlow | 
Installation 
Desktop app : download it from penguin.ooo/download (macOS 11+, Windows 10+, Linux x64). It opens signed in and needs no terminal. 
Server and CLI : 
curl -fsSL https://penguin.ooo/install.sh | sh # Linux / macOS
irm https://penguin.ooo/install.ps1 | iex # Windows (PowerShell)
npm install -g @prismshadow/penguin-cli # npm, Node >= 24 Docker and offline install are in the docs. 
Quick Start 
penguin web # the Web App at http://127.0.0.1:7364, with a first-login link
penguin chat # a conversation in the terminal
penguin run -m "Analyze data.csv and summarize quarterly sales" # one task Add a model on the Models page. The desktop app and the CLI share ~/.penguin/data . To embed the engine, see the SDK quick start . 
Development 
pnpm install && pnpm build # build first: core's exports point at dist/
pnpm dev # backend + web app together Every design decision is an RFC in rfcs/ , indexed at penguin.ooo/rfcs . Using a coding agent? The development Skills for this repository are in .agents/skills/ ; Claude Code loads them through the .claude symlink. 
See CONTRIBUTING.md for the dev commands, quality gates, repo layout and changelog rule. 
Contributors 
Thanks to everyone who has contributed to PenguinHarness! 

Citation 
If you use PenguinHarness in your research, please cite: 
@software{penguinharness2026,
author = {{PrismShadow Team}},
title = {PenguinHarness: Efficient Self-Improving Harness for Everyone},
year = {2026},
url = {https://github.com/Prism-Shadow/penguin-harness},
license = {Apache-2.0}
} Acknowledgements 
This repo benefits from: 
MinGit : the POSIX shell and Git bundled on Windows 
GenericAgent : built-in browser automation 
See THIRD-PARTY-NOTICES.md for their licenses. 
License 
Apache-2.0 © 2026 Prism Shadow 
Logo files and usage guidelines are in assets/ . 
Maintenance team 
Organizations: PrismShadow AI, Qinghe Dynamic 
Maintainers: 
Yaowei Zheng (LlamaFactory, PrismShadow) 
Yangxi Xiang 
Junhao Hu 
Leijun Zhou (PrismShadow) 
Zhihao Liu (PrismShadow) 
Xiang Qu (PrismShadow) 
Hengjin Dou (PrismShadow) 
Ning Wang (Qinghe Dynamic) 
Ming Lu (Qinghe Dynamic) 
Built with ❤️
