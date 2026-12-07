---
confidence: low
created: 2026-06-23
ingested_at: '2026-07-24'
ingested_hash: 8566169e6623c8d87d400fa25ecc601d2e94bf0c
source: https://github.com/stablyai/orca
status: draft
tags:
- type/web-capture
type: web-capture
wiki_status: ingested
---

# GitHub - stablyai/orca: Orca is the ADE for working with a fleet of parallel agents. Run any coding agent with your own subscription. Available on desktop and mobile. · GitHub

> Nguồn: https://github.com/stablyai/orca

stablyai / orca Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 457 
 Star 6.1k 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 Latest commit 
 
 
 History 
 5,300 Commits 
 5,300 Commits 
 
 
 
 
 .github 
 
 
 
 .github 
 
 
 
 
 
 
 
 .husky 
 
 
 
 .husky 
 
 
 
 
 
 
 
 .visual-evidence/ sidebar-nav 
 
 
 
 .visual-evidence/ sidebar-nav 
 
 
 
 
 
 
 
 Casks 
 
 
 
 Casks 
 
 
 
 
 
 
 
 config 
 
 
 
 config 
 
 
 
 
 
 
 
 docs 
 
 
 
 docs 
 
 
 
 
 
 
 
 mobile 
 
 
 
 mobile 
 
 
 
 
 
 
 
 native 
 
 
 
 native 
 
 
 
 
 
 
 
 notes 
 
 
 
 notes 
 
 
 
 
 
 
 
 previews 
 
 
 
 previews 
 
 
 
 
 
 
 
 resources 
 
 
 
 resources 
 
 
 
 
 
 
 
 skills 
 
 
 
 skills 
 
 
 
 
 
 
 
 src 
 
 
 
 src 
 
 
 
 
 
 
 
 tests 
 
 
 
 tests 
 
 
 
 
 
 
 
 tools 
 
 
 
 tools 
 
 
 
 
 
 
 
 .gitattributes 
 
 
 
 .gitattributes 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 .npmrc 
 
 
 
 .npmrc 
 
 
 
 
 
 
 
 .oxfmtrc.json 
 
 
 
 .oxfmtrc.json 
 
 
 
 
 
 
 
 .oxlintrc.json 
 
 
 
 .oxlintrc.json 
 
 
 
 
 
 
 
 AGENTS.md 
 
 
 
 AGENTS.md 
 
 
 
 
 
 
 
 CLAUDE.md 
 
 
 
 CLAUDE.md 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 components.json 
 
 
 
 components.json 
 
 
 
 
 
 
 
 electron.vite.config.ts 
 
 
 
 electron.vite.config.ts 
 
 
 
 
 
 
 
 orca.yaml 
 
 
 
 orca.yaml 
 
 
 
 
 
 
 
 package.json 
 
 
 
 package.json 
 
 
 
 
 
 
 
 pnpm-lock.yaml 
 
 
 
 pnpm-lock.yaml 
 
 
 
 
 
 
 
 tsconfig.json 
 
 
 
 tsconfig.json 
 
 
 
 
 
 
 
 vite.web.config.ts 
 
 
 
 vite.web.config.ts 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 Orca 
 
 
 Español · 中文 · 日本語 · 한국어 
 The AI Orchestrator for 100x builders. Run Codex, ClaudeCode, OpenCode or Pi side-by-side — each in its own worktree, tracked in one place. 
 Download Orca 
 
 
 Features 
 
 Mobile Companion 
 
 Monitor and steer your agents from your phone — get notified when an agent finishes and send follow-ups from anywhere. 
 iOS App Store · Android APK · Docs → 
 
 Parallel Worktrees 
 
 Fan one prompt across five agents, each in its own isolated git worktree — compare the results and merge the winner. 
 Docs → 
 
 Terminal Splits 
 
 Ghostty-class terminals with WebGL rendering, infinite splits, and scrollback that survives restarts. 
 Docs → 
 
 Design Mode 
 
 Click any UI element in a real Chromium window to send its HTML, CSS, and a cropped screenshot straight into your agent's prompt. 
 Docs → 
 
 GitHub & Linear, Native 
 
 Browse PRs, issues, and project boards in-app — open a worktree from any task and review without a context switch. 
 Docs → 
 
 SSH Worktrees 
 
 Run agents on a beefy remote box with full file editing, git, and terminals — auto-reconnect and port forwarding included. 
 Docs → 
 
 Annotate AI Diffs 
 
 Drop comments on any diff line and ship them back to the agent — review, edit, and commit without leaving Orca. 
 Docs → 
 
 Drag Files to Agents 
 
 VS Code's editor with autosave everywhere — drag files or images straight into an agent prompt. 
 Docs → 
 
 Orca CLI 
 
 Agents drive Orca too — script every workflow with orca worktree create , snapshot , click , and fill . 
 Docs → 
 
 Also in the box: 
 Quick open — Search across worktrees, files, agents, commands, and repo context without leaving your flow. 
 Account switcher & usage tracking — See Claude and Codex usage and rate-limit resets, and hot-swap accounts without re-logging in. 
 Rich repo previews — Preview Markdown, images, PDFs, and repo docs in the workspace. 
 Computer Use — Let agents operate desktop apps and visible UI when a workflow needs real interaction. 
 Notifications and unread state — Know when an agent finishes or needs attention, then mark threads unread to come back later. 
 And many, many more — we ship daily, so this list is perpetually behind. The changelog is the real feature list. 
 Supported Agents 
 
 Works with any CLI agent — if it runs in a terminal, it runs in Orca. 
 Claude Code Codex Grok Cursor GitHub Copilot OpenCode Amp OpenClaude Antigravity Pi oh-my-pi Hermes Agent Devin Goose Auggie Autohand Code Charm Cline Codebuff Command Code Continue Droid Kilocode Kimi Kiro Mistral Vibe Qwen Code Rovo Dev + any CLI agent 
 Install 
 
 Desktop — macOS, Windows, Linux 
 
 Download from onOrca.dev 
 Or grab a build directly: macOS Apple Silicon · macOS Intel · Windows (.exe) · Linux AppImage · All builds 
 Or via a package manager: 
 # macOS (Homebrew) brew install --cask stablyai/orca/orca # Arch Linux (AUR) — or stably-orca-git to build from source yay -S stably-orca-bin 
 Mobile Companion — iOS, Android 
 
 Pair with your desktop app to monitor and steer your agents from your phone. 
 iOS: Download on the App Store 
 Android: Download the APK 
 Community & Support 
 
 Discord: Join the community on Discord . 
 Twitter / X: Follow @orca_build for updates and announcements. 
 Feedback & Ideas: We ship fast. Missing something? Request a new feature . 
 Privacy: See the privacy & telemetry docs for what anonymous usage data Orca collects and how to opt out. 
 Show Support: Star this repo to follow along with our daily ships. 
 Developing 
 
 Want to contribute or run locally? See our CONTRIBUTING.md guide. 
 License 
 
 Orca is free and open source under the MIT License . 
 
 
 
 
 
 
 
 
 About 
 Orca is the ADE for working with a fleet of parallel agents. Run any coding agent with your own subscription. Available on desktop and mobile. 
 onOrca.dev 
 Topics 
 cli terminal opencode ide devtools mobile-app orchestration pi codex ai-agents ade worktrees ghostty claude-code parallel-agents cursor-agent agent-ide yc-backed 
 
 Resources 
 Readme 
 License 
 MIT license 
 Contributing 
 Contributing 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 Activity 
 Custom properties 
 Stars 
 6.1k stars 
 Watchers 
 12 watching 
 Forks 
 457 forks 
 Report repository 
 
 
 
 Releases 638 
 v1.4.93 Latest 
 Jun 23, 2026 
 
 + 637 releases 
 
 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 
 
 Contributors 
 
 
 
 
 
 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 
 
 Languages 
 
 TypeScript 97.2% 
 JavaScript 1.6% 
 Swift 0.4% 
 CSS 0.4% 
 HTML 0.2% 
 PowerShell 0.1% 
 Other 0.1%