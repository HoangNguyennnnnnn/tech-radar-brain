---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/ccch1mneyyy/dsh-TUI
---

# ccch1mneyyy/dsh-TUI

> Nguồn: https://github.com/ccch1mneyyy/dsh-TUI

DSH's officially top-recommended TUI plugin — high performance, low overhead, cute pixel whale, smooth mouse interaction. One-command install via npm. / DSH 官方首推的 TUI 插件，高性能低占用，可爱像素鲸鱼，流畅鼠标交互，npm 一键安装 
https://tui.chimneys.ai/ 
English · 简体中文 · Docs · Releases 

Quick Start 
Windows one-click installer (x64) : download dsh-tui-setup-win-x64.exe from Releases — per-user, no admin, fully offline, with Node and DSH bundled. 
CLI install (Node ^24.22.3 || >=26.13.1 for current DSH, pnpm ≥10): 
npm install -g @deepseek-ai/dsh @deepseek-harness-tui/dsh-tui
dsh-tui # or short alias: dst Sign in via /auth or /provider (or set DEEPSEEK_API_KEY ), and run /update anytime for a one-shot aligned upgrade. Full setup and troubleshooting: Getting started . 
Windows security note : the default Windows profile runs with danger-full-access and never approval. Tighten it before launching near sensitive credentials or untrusted repos — see Permissions and security boundary . 

Split Workspace, Side-by-Side Diffs & Agent Teams 
Streaming thinking, split diff cards, a resizable Ctrl+B side panel (9 built-in panels, plus a task timeline with the DSH timeline plugin), clickable timeline rail, segmented context bar, and live TPS gauge — rendered natively in your terminal. 

One Terminal UI, Multiple Coding Kernels 
Switch seamlessly between DSH , Claude , and Codex via /kernel with native brand themes & companions; import existing histories read-only with dsh-tui migrate . 

ACP agents also use the shared UI: acp-agy , acp-opencode , acp-gemini , acp-qwen , and acp-pi . Install the corresponding CLI first, then choose it with /kernel or dsh-tui --backend <id> . Available features depend on the agent's advertised capabilities; Pi uses the community pi-acp bridge. See ACP architecture and limits . 
For agy, an open session's /login offers advertised methods and saves Gemini keys through the host credential store. Headless hosts can authenticate before opening a conversation with openAgyAuthentication . First-start TUI login and delivery of Google sign-in links to remote devices still have the limits described in Antigravity login . 

Two Theme Families: Mist Blue & Sakura Pink 
/theme opens a picker with a live preview. Each family ships a light, a dark, and a 16-color ANSI theme; auto follows your terminal background, and JSON files under ~/.dsh-tui/themes/ add your own. 

Guides: Claude backend · Codex backend · Session migration · Agent Teams · Themes 

Quick Reference 

| Entry | Purpose |
|---|---|
| dsh-tui / dst · dst -p "task" | Launch TUI · headless automation CLI ( Automation CLI ) |
| dsh-tui update · doctor · safe | One-shot aligned upgrade · pre-flight checks · diagnostics & rescue |
| dsh-tui migrate [agent] | Read-only import from Claude Code, Codex, OMP, zcode, or Grok Build |
| /model /kernel /resume /team /settings | Model & effort · switch kernel · session manager · Agent Teams · settings |
| Ctrl+B · Ctrl+O · Ctrl+R · Esc×2 · ? | Side panel · toggle details · project history search · rewind · all shortcuts | 
Full commands, Mermaid / LaTeX / Kitty & Sixel images (with colored half-block transcript thumbnails when graphics are unavailable), notifications, and mouse controls: Interaction and commands · User guide . 
Plugin Ecosystem 
Install and manage extensions directly inside the TUI (community directory at dsh-tui-ecosystem ; guides at Plugin overview and Admission & development ): 
/plugin install /path/to/repo
/plugin install https://github.com/exam/ple.git
/plugin install @scope/package@1.2.3 Documentation 

| Topic | Guides |
|---|---|
| Get started | Getting started · VS Code · Session migration |
| Use & customize | User guide · Keys and commands · Configuration · Themes |
| Backends & CLI | Claude backend · Codex backend · Automation CLI |
| Internals & contribute | Architecture · Contributing · Roadmap · All docs (bilingual) | 
Featured & Listed 
First community plugin recommended by the official lead of DeepSeek Harness , featured on the official WeChat account , listed on dshfind , and ranked #7 on GitHub Trending daily (TypeScript). 

Community & Acknowledgments 
Join dsh-tui-ecosystem and our Chinese-language chat groups (please read the Code of Conduct ); companion projects live on Friends' Links . 
The pixel whale's 22 hand-drawn frames and idle behaviors are ported from dsh-ui-whale by @lhh010 (BSD-3-Clause). Thank you for the art and inspiration 🐋💜 

| WeChat group 4 (refreshes every ~7 days) | QQ group (572549239) |
|---|---| 
Maintainers & Contributors 

| ccch1mneyyy Core development & maintenance | CikeSeven Performance & stability | T-Auto Architecture & ecosystem adaptation | AdamPlatin123 Security & interaction | Nagi-ovo Test infrastructure & terminal rendering |
|---|---|---|---|---| 
※ In no particular order 

License 
MIT
