---
type: rss-capture
created: 2026-08-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/traycerai/traycer
---

# traycerai/traycer

> Nguồn: https://github.com/traycerai/traycer

Traycer: Nerve Center for Agentic Coding 
 https://traycer.ai 
 Download · Docs · Releases · Contributing 
 
 
 
 
 Traycer is an open-source AI orchestration app for advanced agent orchestration. Bring your existing provider subscriptions and run multiple agents in parallel without losing context, using shared memory across all models and providers. 
 Switch models instantly within the same agent, orchestrate agent-to-agent communication, and collaborate in real time. 
 
 Features 
 Bring Your Own Agent (BYOA): Connect your existing coding agents without paying twice, or use Traycer's own inference subscription. 
 Unified Context: Instantly switch to another model within the same agent. The context window is seamlessly shared across all providers. 
 Agent-to-Agent Communication: Create automated loops where agents talk among themselves to debate architecture or peer-review code. Every agent can be referenced; reading a transcript and delivering a message are narrower and depend on user, Host, and runtime - see the capability matrix . 
 Collaboration: Invite team members to collaborate using shareable boards, real-time editing, and ticket assignment features directly in the workspace. 
 Cross-Device Sync: Maintain the same agent state on any device, any OS. 
 Installation 
 Platform Install 
 macOS (Apple Silicon) Download .dmg (arm64) 
 macOS (Intel) Download .dmg (x64) 
 Linux (AppImage) Download .AppImage 
 Linux (Debian/Ubuntu) Download .deb 
 Linux (Fedora/RHEL) Download .rpm 
 Windows (x64) Download .exe 
 See the latest release for all available builds. 
 Coding Agents and Subscriptions 
 An agent is the durable session you create in a Task; you work with it through a Chat or Terminal interface. A coding agent is the underlying provider that powers it. Traycer connects seamlessly with the subscriptions you already own, rather than locking you into an isolated ecosystem. Supported coding agents currently include: 
 Coding agent Status 
 Claude Code Fully supported 
 Codex Fully supported 
 Cursor Fully supported 
 OpenCode Fully supported 
 Traycer Native inference subscription 
 See Coding Agents for setup commands and provider-specific configurations. 
 Collaboration Features 
 Traycer is built for teams. The integrated collaboration features allow multiple developers to jump into the same shared workspace. You can assign tickets to specific agents, use shareable boards to visualize your development progress, and co-edit code alongside your AI loops. 
 See our Sharing docs for details on team management and sharing configurations. 
 Privacy 
 Your code is processed in-memory and never stored or used for training. Prompts and conversations follow Privacy Mode (default on for Team plans, opt-in for individuals); with it off, prompts may be logged to help improve our Services. 
 Agent requests for the CLI providers you configure go directly to that provider; Traycer's own inference is served by Traycer. Crash reporting (Sentry) and analytics (PostHog) may be enabled in release builds. 
 See our full Privacy Policy for details. 
 Documentation 
 For setup, configuration, agent integrations, and provider-specific behavior, head over to our docs . 
 Contributing 
 We welcome contributions! See CONTRIBUTING.md to get started and our Code of Conduct . Commits must be signed off under the Developer Certificate of Origin (DCO) . You can also open an issue for bugs and feature requests. 
 Security: Please don't report security vulnerabilities through public GitHub issues. Report them privately via the email support@traycer.ai . See the Security Policy for details. 
 Community 
 Join the Traycer community to get help, share feedback, and connect with other users: 
 Discord — Chat with the team and community 
 X / Twitter — Follow for updates and announcements 
 YouTube — Subscribe for walkthroughs and other Traycer videos. 
 License 
 Licensed under the MIT License .
