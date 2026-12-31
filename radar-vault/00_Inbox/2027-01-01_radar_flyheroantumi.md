---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/flyhero/antumi
---

# flyhero/antumi

> Nguồn: https://github.com/flyhero/antumi

多Agent工作台，额度看得见、用完不断档、多个Agent相互协作，多任务并行开发。| Multi-agent workbench for Claude Code, Codex, Cursor and more. See your quota, keep working when it runs out, run tasks in parallel, let agents delegate. 
https://antumi.top 
Antumi 
Build in parallel. Review in one place. 
Antumi is an open-source workspace that runs Claude Code, Codex and 22 more coding agents side by side. 
Bring your existing accounts, and review their work from your desk or your phone. 

Download · Teams · Mobile · User guide · 简体中文 
Left: review, tests and a wider check go to three agents. Right: an agent tries its own change in the browser. Bottom: how much of each plan is used. All screenshots use sample data. 

Download 

| Platform | Install |
|---|---|
| macOS | Choose macos-arm64.dmg for Apple silicon or macos-x64.dmg for Intel. Drag Antumi to Applications and follow the first launch instructions . |
| Windows | windows-x64.exe . Agents can also run in WSL . |
| Linux | x64 .deb or .AppImage . |
| Phone | Android APK · iOS beta · HarmonyOS HAP ( sign it first ) |
| HarmonyOS PC | Build from source (Chinese) |
| Web | Turn on Settings → Web access in the desktop app, then use Antumi in a browser . Needs 0.23.4 or later. | 
Pick up where you left off 
Bring what you already have. Nothing starts from scratch: 
Agents are detected. On launch, Antumi finds the Claude Code, Codex and other CLIs already installed and signed in on your computer, and uses your existing accounts. No Antumi account is required. 
Conversations continue. Pick up a half-finished terminal conversation in one click, or import your whole history with Import sessions under Settings → Chats . 
Agents can be imported. Existing agent definitions (Markdown) import from files, folders or GitHub links. See how to create one . 
When you're ready, hand over your first Git task . The agent works on its own branch, you read the diff in the inspector, and accept when satisfied. 
Give a task to a team 
Save instructions, memory and permissions for each role under Agents . Create a read-only reviewer and try @Reviewer Which tests are missing from this change? The reviewer works in a separate conversation and reports back in the original thread. 
Still weighing options? Let agents compare approaches in a group chat , then turn the conclusion into a task. Assign it to a team and the lead splits up the work. Frontend and backend developers build in parallel, and a tester checks the result. You can give any member further instructions in their chat. 

Pick up on your phone 
On your computer, open Settings → Phone , enable Allow phones to connect and click Add a phone . Tap Add a computer on your phone, scan the QR code and compare the six-digit codes. Choose View and operate to approve commands, send tasks back for changes or accept the results. 

Agents keep running on the computer when your phone disconnects. Keep the computer awake. Away from home, you can connect via Tailscale or a self-hosted bridge , or send messages through WeChat . 
Keep work moving between check-ins 
Triage incoming bugs. Connect GitHub, Jira, Linear or ZenTao through plugins. Set up issue automation to investigate new reports, create fix tasks or post findings back to the issue. 
Start each morning with a code review. Schedule a weekday routine to check yesterday’s commits for risks and missing tests. Hand the follow-up to another agent or team. 
Answer project questions in chat. Connect Slack, Feishu, Lark, DingTalk or WeCom . The agent replies in the channel when someone mentions it. By default it can only read the projects you choose. 
Keep going when quota runs out. For agents with multiple accounts , Antumi can switch to an available account when it detects a quota limit. You can also hand the conversation to another agent . 
Supported agents 

Documentation and development 
Tasks, conversations and settings live on the machine running your agents by default. Model requests go to the provider you choose. You can also run agents on a remote machine over SSH (Chinese). 
Changelog · Data storage · FAQ · Add an agent · Contributing · Write a plugin · Architecture (Chinese) 
How do I run it from source? You need Node ≥ 22.14 and pnpm 12. 
git clone https://github.com/flyhero/antumi.git
cd antumi
pnpm install
ANTUMI_HOME=~/.antumi-demo pnpm dev ANTUMI_HOME points at a test directory so your real data stays untouched. Packaging steps are in Releasing . 
Community and support 
Join the Discord server to ask questions and share your setup, or open an issue to report a bug or request a feature. There is also a WeChat group on the community page . 
Thanks to the LINUX DO and V2EX communities for their support. 
Sponsor 
Thank you to everyone who funds development, covers certificate costs or provides relay servers. 
The WeChat and Alipay codes are on the website's sponsor page . Leave your nickname or GitHub username in the payment note and you will be thanked on the sponsor wall . 
Contributors 
Star history
