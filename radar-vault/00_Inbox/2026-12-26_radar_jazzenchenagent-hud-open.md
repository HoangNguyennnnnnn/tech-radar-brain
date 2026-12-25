---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/jazzenchen/agent-hud-open
---

# jazzenchen/agent-hud-open

> Nguồn: https://github.com/jazzenchen/agent-hud-open

A HUD for Claude Code, Codex and 25 more coding agents. Know your quotas, tokens and sessions at a glance, answer requests and jump back in one click. On Mac, Windows and Linux, your phone and your watch. 
https://agenthud.app 
Agent HUD 
One workbench for your AI agents. 
On your screen. On your phone. On your wrist. 

English · 简体中文 · Website · Discord · WeChat group · Supported agents · Documentation 

Every agent's sessions in one page, served by your own computer · Sample data 
Your agents work on your computer. Agent HUD puts them in one place: see who is working and who is waiting, pick up a conversation, make the next decision. At your desk, and after you leave it. 
Install 
brew install --cask jazzenchen/tap/agent-hud # Mac, with Homebrew
npx @agenthud/install # Mac, Windows or Linux, with Node.js Or download the release . If Agent HUD is useful to you, a star helps other people find it. 
One workbench, in any browser. 
Every session, in one place. The release serves the page above from your own computer. Open it on this computer, or on a phone, tablet or another computer on the same network. 
See who is waiting : every session, grouped by project, with its agent's mark. 
Approve right there : allow or deny a tool call, answer a question, reply, or start a new session. 
Follow the work : the plan as it advances, and what the agent changed in each file. 
On your screen. 
Your agents, at a glance. The edge of your screen tells you who is still busy, who is done and who is waiting for you. 

Notch mode at a MacBook's notch · Simple mode on any screen edge · Sample data 
Glow : one colour per agent, from its most used quota. Green, yellow from 70% used, red from 90%. 
Hover : quotas with their resets, balances, the last 24 hours of tokens, and the sessions. 
Requests : approve, deny or answer right on the HUD, then jump back to the session in one click. 
On your phone. 
Keep moving when decisions are needed. On iPhone, check progress, read replies and continue the conversation. When an agent reaches something only you can decide, you answer it there. 

On your wrist. 
Start from your wrist, continue on iPhone. Raise your wrist and say an idea, and it becomes a session on the Mac at home. The reply comes back to your watch. 

A note spoken to Apple Watch becomes a Codex session on the Mac · Phone and watch away from home need Agent HUD Remote 
Let your agents talk to each other. 
Continue a conversation. When Agent HUD manages a compatible Claude Code or Codex session, you can choose the model and reasoning effort for the next turn. Hand back tries to reopen the original client. If Claude Desktop is waiting for your first message, queued agent messages follow that first turn. 
Messages waiting for you. Queue a message for the original session, view the conversation, or send it to a new session without its history. Cancel sending stops further delivery attempts by Agent HUD. A message already accepted by the client may still run. 
Your agents use Agent HUD too. Through its built-in MCP server, Claude Code can ask a Codex session to review a change and get the answer back, or start a new session and hand the task over. 
A message, not the conversation : only what the agent writes goes across. The project itself is the shared context. 
Build your own UI : tell an agent how you want the HUD to look, see the preview, and keep it with Save . 
Agents messaging each other 
Supported agents 

Install and sign in to the agents you want to follow; Agent HUD finds them by itself. These four do everything: 

| Agent | Quota | Live status | Approvals | Questions | Replies | One click back | Agent messages |
|---|---|---|---|---|---|---|---|
| Claude Code | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Codex | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Antigravity | ✓ | ✓ | Opt-in | Opt-in | Opt-in | App | Opt-in |
| DeepSeek Harness | Balance | ✓ | ✓ | ✓ | ✓ | Window | ✓ | 
Known issue: Antigravity. The Opt-in features above are off by default. Agent HUD can work with Antigravity in two ways. You turn one on by hand in Settings → Agents → Antigravity → Route, after reading what it risks, and the choice is yours. 
agy , Antigravity's command line (recommended). Google's terms allow it. You can start a session, list models, refresh your quota and send follow-ups to CLI sessions managed by Agent HUD. Interacting with Antigravity Desktop or IDE requires Language Server, even when the conversation is idle. agy has a known bug: since 1.5.17, a newly started agy can take over a conversation another agy is running ( antigravity-cli#1884 ), which can disturb your work and use quota, sometimes a lot. We reproduced it on 1.5.18 and 1.5.21 and found no way to prevent it from outside, so we advise using this route only when no other Antigravity CLI session is at work. 
Antigravity's local language server. It brings every Opt-in feature above, in the desktop app too. Google's support has said third-party apps should never call this internal interface , and Google's terms allow only supported interfaces and say it may suspend your Antigravity access for breaking them, with a way to appeal. We recommend agy instead. 
With either route or none, One click back opens Antigravity or the session's folder, not the exact conversation, and Agent HUD never reads Antigravity's saved sign-in. With no route on, sessions, tokens, live status and the quota from the CLI's status line still work; on Windows, where the status line cannot be installed, the quota needs one of the routes. More: our question to Google and #214 . 
The other 25 agents, and what works with each 
| Agent | Tokens and sessions | Quota | Live status | Approvals | Questions | Replies | One click back | Turns and calls | Agent messages |
|---|---|---|---|---|---|---|---|---|---|
| Claude Code | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Codex | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| DeepSeek Harness | ✓ | Balance | ✓ | ✓ | ✓ | ✓ | Window | ✓ | ✓ |
| Antigravity | ✓ | ✓ | ✓ | Opt-in | Opt-in | Opt-in | App | ✓ | Opt-in |
| Gemini Desktop | Sessions | Manual | | | | | ✓ | | |
| Cursor | ✓ | ✓ | ✓ | | | ✓ | ✓ | | Limited |
| Grok CLI | ✓ | ✓ | ✓ | | | ✓ | | | |
| Grok Bot | ✓ | ✓ | ✓ | | | ✓ | ✓ | | |
| GitHub Copilot CLI | ✓ | ✓ | ✓ | ✓ | | ✓ | | | |
| OpenCode | ✓ | ✓ | | | | ✓ | ✓ | | ✓ |
| Kilo Code | ✓ | | | | | ✓ | ✓ | | |
| MiMo Code | ✓ | | | | | ✓ | ✓ | | |
| Kimi | ✓ | ✓ | ✓ | | | ✓ | | | ✓ |
| Pi | ✓ | ✓ | ✓ | | | ✓ | ✓ | | ✓ |
| Oh My Pi | ✓ | | ✓ | | | ✓ | ✓ | | |
| OpenClaw | ✓ | | | | | | | | |
| Hermes Agent | ✓ | ✓ | ✓ | | | ✓ | | | |
| Factory Droid | ✓ | ✓ | ✓ | ✓ | | ✓ | | | |
| TRAE | Sessions | ✓ | ✓ | | | ✓ | | | Limited |
| Qoder | ✓ | ✓ | ✓ | ✓ | | ✓ | | ✓ | Limited |
| ZCode | ✓ | | ✓ | ✓ | ✓ | ✓ | | | Limited |
| CodeBuddy | ✓ | | | ✓ | | ✓ | | | |
| WorkBuddy | ✓ | ✓ | | ✓ | | ✓ | | | Limited |
| Qwen Code | ✓ | | | ✓ | | ✓ | | | |
| Devin | ✓ | ✓ | | ✓ | | ✓ | ✓ | | |
| Cline | ✓ | ✓ | | | | | | | |
| Roo Code | ✓ | | | | | | | | |
| Goose | ✓ | | | | | | | | |
| Alma | ✓ | | | | | | | | | 
Gemini Desktop on macOS lists cached conversations by local ID and opens them in Gemini. A local task folder identifies a Task. Gemini encrypts titles and messages. Quota and Task approval alerts is off by default. Enable it in Agent HUD under Settings → Agents → Gemini Desktop and grant Accessibility access when prompted. To read quota, open Settings → Usage limits in Gemini’s English interface and refresh in Agent HUD. Code mode shares Antigravity’s sessions, counted once under Antigravity. With Accessibility enabled, HUD also alerts you to Task folder permission cards visible in Gemini. Approve or cancel in Gemini. 
Limited messaging means a message goes in only when one of the session's turns ends: an idle session does not get it until you start another turn there. 
Kimi : while the Kimi Code app or kimi web is open, an idle Kimi Code session takes a message at once and agents can start new Kimi Code sessions. This is on by default; turn off Kimi Code's KAP server in Settings → Agents → Kimi Code to stop it. Agent HUD uses KAP, the protocol Kimi documents for other agents , and never starts Kimi Code itself. With it off, or with Kimi Code closed, a message goes in when one of the session's turns ends. 
Also: the GLM Coding Plan , OpenCode Go , MiniMax and Volcengine Ark plan quotas. Qoder includes Qoder CN and QoderWork, TRAE includes TRAE CN, and Devin includes the CLI and Devin Desktop. Codex CLI approvals need its hook trusted in Codex (the Codex app's need nothing), DeepSeek Harness approvals and questions need Agent HUD's plugin (Settings → Agents → DeepSeek), and Copilot's approvals and quota are each turned on in Settings. Qoder's, WorkBuddy's and TRAE's quotas show once you sign in to the vendor's site in Agent HUD's own window. TRAE reports no tokens, so only its sessions show, and it runs Agent HUD's hooks once you turn on its global hooks. Qoder records tokens, and so its turns, only for a model on your own key or with QODER_EXPOSE_TOKEN_USAGE set. A jump back to a terminal pane needs iTerm2, and Cursor opens a cloud agent's chat but only a local chat's folder. DeepSeek Harness's one click back brings its desktop app's window forward on macOS and Windows, not the session itself; on Windows the link already names the session, for when Harness supports it. An agent marked Limited under Agent messages takes a message only when one of its turns ends, not while idle, and cannot be started in a new session; only an interactive Qoder CLI session takes one while idle. OpenCode 2, Qoder CN and QoderWork take agent messages without sending them. Factory Droid's quota needs a Factory API key, and Devin's quotas come from its CLI's local cache. Cursor's tokens come from Cursor 3.27 or later. Grok Bot's bots run on Cursor's servers, which report each bot's daily tokens; an account merged into SuperGrok reports none, so only its sessions show. Grok Bot's weekly quota comes from the same servers when Cursor is signed in to the Bot's account, otherwise from the Bot's own cache, which it refreshes only while in use. An account merged into SuperGrok has one weekly limit for Cursor and Grok Bot, and Cursor's block shows it as Cursor does. 
Know your token usage. 
Quotas tell you how much is left. Token usage shows you how it was spent : which agents, models and sessions, and how that changed over time. 

| Dimension | What you can track |
|---|---|
| Time | Today, the last 7, 30 or 90 days, or a year. Every token stays on your computer. |
| Agents and models | Each agent's share, tokens and cost, and the models behind them. |
| Sessions and turns | A session's tokens with its sub-agents' part, context fill and cache hits. |
| Cost and plans | An estimate at list price, and what each plan's usage would cost at API prices. | 
Small footprint. 
A HUD runs all day, so staying light is part of the experience. Measured on a real Mac while idle, not claimed: 

| about 7% of one CPU core | about 240 MB of memory | about 0.1 Wh over an 8-hour day |
|---|---|---| 
Built with Tauri 2: a Rust core, a React interface, and a thin native layer for each system. macOS and Windows today; Linux in preview. How it is measured 
Agent HUD Remote. 
Your agents, wherever you are. On the same network everything marked ✓ is free. Remote carries it to any network through your own iCloud, and adds what is marked ★. 

| | iPhone | Apple Watch |
|---|---|---|
| Quotas, balances, token statistics and sessions | ✓ | ✓ |
| Conversations, and messages to your agents | ★ | ★ |
| Tool calls, questions and plans | ★ | ★ |
| A spoken note that becomes a new session | ★ | ★ |
| Alerts and Live Activities | ★ | ★ | 
✓ Free to use · ★ Needs a subscription 
Check out in the App Store , inside the iPhone app: China mainland · International 
Keep your data safe. 
Read on your computer : the records your agents already keep. Usage history stays in a local database. 
Read from each vendor : quotas and balances, with the agent's existing sign-in. No read sends a message to a model. 
Uploaded : nothing, by a build from this source. 
What the release sends to your iPhone and Apple Watch, and how it is encrypted: your data . 
Community 
Questions, ideas and bug reports are welcome on Discord , on X (@Jazzen_Chen) , in the WeChat group, or in issues . 
Scan with WeChat to join Agent Hud 交流 02 . 

Valid through December 31, 2026 (China time). If the code expires or the group is full, find me on Discord. 
More 
Coming soon · Common questions · Build from source · Documentation · Discord · WeChat group · Apache-2.0 
Star History
