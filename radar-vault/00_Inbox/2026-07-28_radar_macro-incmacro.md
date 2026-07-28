---
type: rss-capture
created: 2026-07-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/macro-inc/macro
---

# macro-inc/macro

> Nguồn: https://github.com/macro-inc/macro

Macro is a unified interface for email, messages, tasks, calls, agents, pull requests, docs, crm — linked together with shared AI memory. 
 Sign up · Docs · Book demo · Website · Feature requests · Contribute · Hiring 
 
 Macro is the all-in-one workspace that combines email, messages, docs, tasks, code, agents, calls, and CRM into a single fast interface. With shared team-level memory, everything in your workspace is @linked and queryable, so you and your agents never lose context. 
 Macro has raised $30m led by a16z. We are based in NYC. 
 Features 
 Full documentation lives at docs.macro.com : 
 Email : the fastest, smartest email client. The best of Superhuman, Gmail, and Outlook in one keyboard-first inbox. Multi-account, unified, with shared inboxes. 
 Messages : team chat built for focused deep work. Channels and DMs for focused technical discussions. 
 Tasks : keyboard-first tasks built around chat messages that agents can close. Nothing stranded elsewhere. 
 Docs : collaborative, version-controlled, markdown-native docs built for agents. Real-time and built on CRDTs. 
 Canvas : 2D board with embedded @links to tasks, files, and emails. 
 Agents : unified team-level memory, the most knowledgeable "person" at your company. Takes action on your behalf. 
 Calls : recorded, transcribed, and logged to team memory. 
 File storage : auto-imported from email and channels, fully searchable. 
 Pull requests : linked to tasks, embeddable in channels, available to agents. 
 CRM : contact objects, custom properties, email sync, enrichment. 
 A few ideas make the blocks work as one system: 
 Bidirectional @linking : @mention a doc in a message and both know about each other. Your workspace becomes a web of context you can navigate in either direction. 
 Channel-based permissions : anything you @mention in a channel is automatically shared with its members. Join a channel, gain access; leave, lose it. No permission-request dance. 
 Unified memory : agents remember what your whole team is doing across email, messages, tasks, docs, and calls, not just your own chat history. Refreshed nightly. 
 One inbox : emails, channel messages, task assignments, @mentions, and agent responses all land in one place, split into Signal and Noise. 
 Built for speed: keyboard-first everywhere. 
 Additional Resources: 
 Getting started : setup and the core workflow 
 Key concepts : blocks, mentions, properties, and permissions 
 Keyboard shortcuts : the complete reference 
 Agents & MCP : connect AI clients to your workspace 
 FAQ : comparisons, licensing, self-hosting, and data questions 
 Changelog : what shipped each month 
 Getting started 
 Sign up and connect your Gmail or Google Workspace account. Macro runs in any modern browser, with an iOS app for your phone. The getting started guide takes you from a fresh account to a working setup in about 15 minutes. Coming from Notion, Slack, Superhuman, or Linear? See Switch to Macro . 
 Agents & MCP 
 Your coding agents can use Macro too. Point Claude Code, Codex, or any MCP client at your workspace: 
 claude mcp add --transport http macro https://mcp-server.macro.com/mcp See MCP setup and agent recipes for what they can do once connected. 
 Repository layout 
 apps/ contains the web/desktop application and product documentation site. 
 services/ contains deployable services, workers, and Lambda handlers. 
 crates/ contains reusable Rust libraries, models, and clients. 
 packages/ contains shared JavaScript and TypeScript packages. 
 docker/ , tooling/ , docs/ , and static_assets/ contain repository support files. 
 The Cargo and Bun workspaces are rooted at the repository top level. See Running locally for setup and development commands. 
 Security 
 Enterprise-grade security. Zero data retention with model providers, including no training on customer data. SOC 2 Type II certified. We welcome responsible security reports and pay bounties in accordance with severity and impact. Send reports to security@macro.com . 
 License 
 Macro is fully open source — not "open core" — under the GNU Affero General Public License v3.0. See LICENSE.txt for details. 
 You can self-host Macro under the terms of the AGPLv3; the FAQ covers what that involves. If you want to build on top of Macro under a different license, contact licensing@macro.com . For managed hosting or commercial arrangements, contact self-host@macro.com . 
 Community 
 Have an idea, want to contribute, or want to work on Macro? 
 Feature requests: contact@macro.com 
 Contributions: see our contribution guidelines 
 Hiring: teo@macro.com
