---
type: rss-capture
created: 2026-12-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/LodyAI/Lody
---

# LodyAI/Lody

> Nguồn: https://github.com/LodyAI/Lody

Open-source (Apache-2.0) workspace for Claude Code, Codex, Antigravity & ACP coding agents on desktop & mobile — parallel Git worktrees, local-first sync, and team session sharing. 
https://lody.ai 

Lody 
One workspace for all your coding agents. 
Run Claude Code, Codex, and others on your machines — multi-device, multi-agent. Collaborate when you're ready. 
Download · Docs · Quickstart · iOS · Android · Discord 
English · 简体中文 

Every device, connected. One command adds a machine. Continue on native iOS or Android. 
Different agents, different machines. Switch mid-chat, or let one agent delegate to others with @Role . 
Test beside the chat. Operate a remote iOS or Android simulator, or annotate a live web page directly. 
Multiplayer when you need it. Keep threads private, share with teammates, or open live sessions to your workspace. 

11 built-in providers , 3 Claude-compatible presets (GLM, MiMo, MiniMax), and the open ACP Registry . 
Any ACP -compatible agent works — or implement ACP to connect your own harness. 
Quick start 
Install and sign in: Download from lody.ai/download (or brew install --cask lody on macOS) and sign in. Pair the native iOS or Android app to keep going from anywhere. 
Connect an agent: Open Settings → AI Providers to add Claude Code, Codex, or another supported provider . 
Open a project and start coding: Pick a local folder or GitHub/GitLab repo. Already using Claude Code or Codex? Your local agent configs, plugins, skills, CLAUDE.md / AGENTS.md , and terminal commands carry over untouched — and you can import local history. 
Connect a remote server or cloud VM (optional) 
macOS / Linux: 
curl -fsSL https://api.lody.ai/install.sh | sh Windows (PowerShell): 
irm https://api.lody.ai/install.ps1 | iex Inspect script, installer options, and npm Inspect first: curl -fsSL https://api.lody.ai/install.sh | less . The installer downloads a SHA-256-verified runtime with bundled Node.js (no system Node required), signs in, and starts the daemon. 
Options: --channel stable|nightly , --no-start , --no-modify-path , --replace (PowerShell: -Channel , -NoStart , -NoModifyPath , -Replace ). 
Headless machines: Without a browser, the installer prints a sign-in link; or choose Add machine → Command line in the app for a one-time pairing token. 
Updates & npm: macOS and Linux daemons update via lody upgrade ; Windows reruns the installer. npm install -g lody and npx lody are available but not auto-updated. 
In practice 
Share live sessions 
Browse active teammate sessions by avatar in All Tasks and control visibility per conversation: keep it Private , Add member to share with specific people, open it to the workspace ( Team read-only or Team can edit on shared machines), or Publish to the web as a public read-only link. Docs → 

Switch agents mid-chat 
Hit a quota limit or want a second opinion? Hand the same thread and uncommitted files between Claude Code, Codex, Antigravity, Kimi, or any ACP agent — or enable auto-resume when Claude quota resets. Walkthrough → 

Orchestrate with @Role 
Bundle a machine, agent, model, and instructions into a reusable @Role . One coordinator fans out parallel sub-conversations — across different agents, OS targets, and machines for GitHub/GitLab repos — each in its own Git worktree, reporting back when done. Local projects stay on the same machine. Guide → 

Run your day from Today 
Drag running sessions into Today to watch live status, turn outline bullets into agent tasks in one click, and pin Today beside the workspace to jump between active threads. Docs → 

Land PRs with Auto Delivery 
Track GitHub PRs and GitLab MRs across repos in one Pull Requests view with live CI, merge-queue status, and linked sessions. Turn on Auto Delivery to fix failing CI, resolve conflicts, and merge automatically — including self-hosted GitLab. Docs → 

Files, diffs, terminal — without leaving 
Browse the remote file tree, review syntax-highlighted diffs on any connected machine, and run commands in the integrated terminal — all without leaving the conversation. Docs → 

Simulators & web preview 
Operate a remote iOS Simulator or Android Emulator next to the thread, or open remote dev servers in the built-in browser / Lody Preview (with imported local cookies) to click elements and send annotations straight to the agent. Docs → 

Everyday workflow 
Triage threads 
Drag conversations across custom sidebar sections, snooze non-urgent work to Later , or Settle finished threads out of Focus . Docs → 

Fork any turn or copy full context 
Fork any turn into a new tab or fresh Git worktree to explore an alternate approach without disturbing the original, or copy the full conversation as Markdown. Docs → 

Native GenUI controls 
Agents render interactive GenUI controls — sliders, tables, visual previews — natively on desktop and mobile. Docs → 

Schedule any message 
Turn any message into a delayed prompt or a recurring Schedule from the chat composer — pick a time, flip Repeat , done. Docs → 

Built-in Lody MCP 
Every agent in Lody automatically receives Lody's built-in MCP server — alongside 15 one-click OAuth MCP integrations (Linear, Sentry, Notion, Supabase, Figma, or custom stdio / HTTP servers) with per-turn toggles: 
Orchestrate other agents: Spin up child sessions, live-steer running threads, read transcripts, and poll batch status — all from inside a conversation. 
Automate on a schedule: Create recurring tasks and register condition-driven workflows that fire without manual intervention. 
Control the workspace: Read and edit Today notes, manage @Role presets, launch iOS/Android simulator & web previews, and configure MCP servers. 
Docs → 

Lody CLI 
The lody CLI runs the background daemon that connects any machine to Lody, and gives CI pipelines, shell scripts, and Personal Agents (GrokBot, Muse, Dot) a direct way to dispatch, steer, and monitor coding agents inside Lody. CLI reference → · Lody Skills → 
# Sign in, run the background daemon, and register a local repo
lody login # interactive login (or --auth <cli-token> for headless/CI)
lody daemon start # background daemon (status | logs | restart | stop | upgrade)
lody project add .

# Dispatch, steer, and observe agents inside Lody
lody session create --workspace my-team --agent-role reviewer \
--repo owner/repo --wait "Review PR #142 for regressions"
lody session chat <sessionId> --steer "Check token refresh race first"
lody session observe <sessionId> --jsonl --follow
lody session history <sessionId> --limit 20

# Control Today notes, schedules, automations, and workspace resources
lody today add --todo "Verify v2.4 OAuth proxy fix"
lody schedule list # create | edit | pause | resume | run
lody automation list # register | run | cancel condition-driven waits
lody machine list && lody agent-role list Connect Personal Agents (GrokBot, Muse, Dot): Install the official lody-cli skill so external agents can discover your workspaces, machines, and @Role presets and orchestrate Lody safely: 
npx skills add LodyAI/skills --skill lody-cli -g Pricing · Privacy · llms.txt · Contributing · Security · X · Discord
