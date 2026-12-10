---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/BytePioneer-AI/codex-host
---

# BytePioneer-AI/codex-host

> Nguồn: https://github.com/BytePioneer-AI/codex-host

Codex-grade GUI for multi-agent coding — seamless cross-harness delegation, multi-agent group chats, and cross-machine agent collaboration. Codex 级简洁体验：跨 Harness 委派 · 多 Agent 群聊 · 跨机器协作。 
https://chost.dev 

English · 简体中文 · 한국어 
Codex-grade interface. Multi-agent collaboration that just works. 
Bring Codex , Claude Code , Antigravity , Grok , Pi , and 20+ coding agents into one clean interface — 
parallel cross-agent delegation, multi-agent group chats, and cross-machine task dispatch; ships with a standalone desktop app, optionally enhances official Codex Desktop, and syncs live across desktop, web, and mobile. 
Download CodexHost · Website → · FAQ · 微信交流群 

Sponsors 

| | Thanks to VibeAPI for sponsoring CodexHost! Built for developers and teams, VibeAPI provides unified access to Codex, Claude, and leading AI models with a traceable self-managed account pool, 99.9% SLA, 95%+ cache hit rate, 24/7 human support, and enterprise invoicing. Learn more about VibeAPI → |
|---|---|
| | Thanks to Mountains API for sponsoring CodexHost! Try Mountains API to access ChatGPT models at lower prices. Check in daily to earn credits, and look out for occasional top-up deals. Sign up now and submit a support ticket to claim 1.00 in API credit! Sign up for Mountains API → | 
Core Strengths 

| Codex-Grade Interface Clutter-free, ready out of the box, with the same crisp desktop feel as official Codex. Ships as a lightweight standalone app, enhances official Desktop, and syncs live to Web and mobile. | Cross-Agent Delegation & Auto Report-Back Type # to dispatch parallel subtasks to different agents (each in its own native session) and receive summaries automatically. Hand off full conversation context to another agent mid-task without losing momentum. | Multi-Agent Group Chats Pull Codex, Claude Code, Antigravity, Grok, and custom role personas into one room. Share memory across agents, define clear ownership, and relay work with @mention . | Multi-Machine Mesh & Cross-Node Delegation Link Mac, Linux, and Windows machines in one click so different agents on different machines delegate directly to each other and stream results back. Approve and steer from your phone anywhere. |
|---|---|---|---| 

Multi-Agent Collaboration: Group Chats, Parallel Delegation & Handoff 
Assign each task to the agent that does it best—pull multiple agents and custom roles into one Group Chat with shared memory and @mention relays, type # in any composer to spin up parallel native child sessions that report back automatically, or use Cross-Harness Handoff to transfer full conversation context cleanly mid-thread. 
Multi-Agent Group Chats & Custom Roles — bring different agents and custom role personas into one room with shared memory, clear ownership splits, and direct @mention handoffs. 
"Have #claude-code write the login logic, #antigravity design the UI & dark mode, #grok check the latest OAuth security docs, and #codex review the diff and run unit tests." 
# Parallel Cross-Agent Delegation — type # to summon any locally available agent and dispatch parallel native child sessions right from the composer, with automatic report-back. 
Lossless Cross-Agent Handoff — package conversation context on any turn and switch cleanly to another agent and model. 
How It Works: Parallel Delegation & Handoff Flow Diagram 

Multi-Machine Mesh & Cross-Node Delegation 
More than viewing another computer remotely — with one-click bidirectional peering , your Mac, Linux servers, and Windows rigs form a private collaboration mesh where different agents on different machines delegate tasks directly to each other and stream results back automatically. 
"Coordinate from my Mac, have Claude Code on my Linux server build and run tests, have Grok on my Windows rig verify Windows compatibility, and bring both reports back together." 
Live Multi-Machine Connection Topology — link Local, Linux GPU Server, Windows Test Rig, and Mac Studio in one click so agents delegate seamlessly across machines. 
Multi-Machine Mesh & Cross-Node Delegation : Bring Macs, Linux servers, and Windows workstations into one unified sidebar over LAN, Tailscale, or encrypted Relay with bidirectional peering. 
Scan-to-Connect Mobile Access : Connect with zero port forwarding and keep approving or steering from your phone; deploy a Self-Hosted Relay whenever compliance requires it. 
Local-First Privacy : Your code, threads, and local CLI credentials stay on your own machines and connect directly to official providers—never proxied through third-party servers. 
Advanced: SSH Remote & Windows Remote Control 
In addition to one-click peering, you can also reuse official Codex Desktop remote channels to control agents on another machine (both sides must run the same CodexHost version): 
macOS / Linux (SSH Remote) : run codexhost remote install && codexhost remote start on the remote host — see SSH Remote Guide → 
Windows (Remote Control · Experimental) : reuses official Remote Control pairing without opening public ports — see Remote Control Guide → 

Download & Install 
1. Installers & Apps (Recommended) 

| Download from Website (Recommended) → macOS · Windows · Linux · Android · iOS (PWA) | GitHub Releases → All release binaries · Linux Guide |
|---|---| 
Windows WinGet: winget install --id BytePioneer-AI.CodexHost --exact 
macOS one-line install (recommended, no Gatekeeper prompt): 
curl -fsSL https://chost.dev/install.sh | bash Note 
macOS manual .dmg shows "App can't be verified" : run xattr -dr com.apple.quarantine /Applications/codexhost.app , or click Open Anyway in System Settings → Privacy & Security . Keep macOS permissions across updates : enable Keep macOS permissions after updates in Settings → Updates . 

2. npm 
npm install -g @codexhost/cli codexhost # Launch desktop (standalone app or enhanced official Codex Desktop)
codexhost app # Open the lightweight standalone app directly
codexhost web # Start local Web UI
codexhost web pair # Set up remote access on a server or over SSH
codexhost status # Check service status
codexhost update # Upgrade to the latest release
codexhost shortcut install|remove|status # Manage macOS/Windows desktop icon
codexhost stop # Stop background services (run before npm reinstall) More troubleshooting (Local Console / Windows portable Codex Desktop) 
Launch failed or official Codex Desktop opened without CodexHost : run codexhost console (Windows: Start Menu → codexhost console ) to open http://127.0.0.1:4399/ for logs, version detection, and updates. 
Windows: portable unpacked Codex Desktop : set CODEXHOST_INSTALL_ROOT to your unpacked directory, exit all running processes, reopen your terminal, and run codexhost : [Environment]::SetEnvironmentVariable("CODEXHOST_INSTALL_ROOT", "D:\CodexPortable", "User") 
One Local Service, Synced Across Every Screen 
Start a task on desktop and pick up the exact same conversation on the standalone app, Web, or your phone—all sessions, delegation trees, and approvals stay synced in real time: 

| Lightweight Standalone App Ready out of the box, lighter footprint. Native Tauri desktop client for macOS, Windows, and Linux—no official Codex Desktop required. | Official Codex Enhanced Keep your habits, multiply your agents. Enhances official Codex Desktop non-invasively without modifying its installer—preserving native diff review, worktrees, and approvals. | Web & Mobile Stay in reach away from your desk. Responsive Web UI paired with the native Android APK and iOS PWA to inspect progress, approve commands, and reply anywhere. |
|---|---|---| 
Lightweight Standalone App — syncs the exact same live sessions, delegation trees, and status as official Codex Desktop. 
Mobile Companion (Android APK / iOS PWA) — browse workspaces & delegation trees, review multi-agent updates, and trigger cross-agent handoffs right from your phone. 
Architecture Overview (How Clients Share One Local Host) 

Native Workbench: Diff Review, Plugins & Usage 
Native Git Diff Review — inspect unstaged changes ( +604 -12 ), changed files tree, and line-by-line hunks right next to active multi-agent sessions, with one-click stage or revert. 

| Cross-Client Plugin Marketplace Install themes, MCP Sync Hub, Sidebar Thread Tree, and Context Insights across both Codex Desktop and CH Web | Unified Multi-Agent Usage & Cost Track spend, tokens, cache hit rate, and daily trends across your harnesses — exportable to CSV |
|---|---| 

Supported Agents 
Directly reuses the official CLIs and subscriptions already logged in on your machine, keeping full native capabilities—native Codex plus 20+ preinstalled coding agents connected through official SDKs, RPC, or ACP : 

Capability Boundaries → · Build a custom Harness → 

FAQ 
Do I need official Codex Desktop installed to use CodexHost? No. CodexHost ships with its own lightweight standalone desktop app (macOS, Windows, Linux) plus Web and mobile clients. If you already use official Codex Desktop, CodexHost can also enhance it non-invasively while keeping everything synced in real time. 
Is CodexHost free and open source? Does it include model credits? Yes, CodexHost is free and open source under LGPL-3.0. It does not bundle accounts or resell credits—it runs the official CLIs and subscriptions you already have logged in on your own machines. 
Can I use Claude Code, Codex, Antigravity, Grok, and others together? Yes. Run them side-by-side in one project tree, delegate parallel subtasks across agents with # (with automatic report-back), pull multiple agents and custom roles into one Group Chat with @mention , or hand off full context mid-conversation. 
Can agents on different machines really delegate tasks to each other? Yes. Once you pair your Mac, Linux servers, and Windows PCs with one-click bidirectional peering, an agent on one machine can delegate tasks directly to any available agent on another machine and receive its report automatically. 
Where do my code, sessions, and credentials go? Everything stays on your own machines. Each agent connects directly to its official provider using your local login—never through a third-party model proxy. Remote access supports LAN, Tailscale, and a self-hosted encrypted Relay. 
Which platforms are supported? Desktop apps for macOS, Windows, and Linux; responsive Web UI; plus native Android APK and iOS PWA to check progress, approve commands, and reply away from your desk. 

微信交流群 
微信交流群 ：扫码加入微信交流群；也可添加个人微信 a28417416 （备注「CodexHost」）拉你进群。 
GitHub : Report bugs or request new agent adapters via Issues , and share workflows or ideas in Discussions . 

Build from Source & Development 
Requirements: Node.js 22.19+ or 24, Rust (plus official Codex Desktop if developing the enhanced desktop mode). See CONTRIBUTING.md and Repository Maintenance . 
git clone https://github.com/BytePioneer-AI/codex-host
cd codex-host
npm ci
npm run start:app # Launch standalone Desktop 
| Command | Purpose |
|---|---|
| npm run start:app | Build and launch standalone Desktop |
| npm run start:web | Build and launch standalone Web UI (hot reload enabled) |
| npm start | Build and launch official Codex Desktop enhanced mode |
| npm stop | Stop local codexhost background services for the current user | 
Acknowledgements & Contributors 
Thanks to the LINUX DO community, Paseo (multi-harness architecture inspiration), DSH (DeepSeek Harness) (Web UI foundation), and everyone contributing to CodexHost. 
Star History 
Code Signing Policy 
Free code signing provided by SignPath.io , certificate by SignPath Foundation . 
Team roles : Repository maintainers of BytePioneer-AI/codex-host act as committers and reviewers; release signing requests in SignPath require manual approval by the project maintainer ( BytePioneer-AI ). 
Scope & build integrity : Windows executables built from this repository and the Windows Inno Setup installers are signed exclusively on GitHub-hosted Actions runners from public repository builds—never on local developer machines. 
Privacy : CodexHost is local-first and does not collect telemetry or transfer user data to third-party servers. See Privacy Policy . 
License 
Released under the LGPL-3.0 License.
