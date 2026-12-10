---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/riseandignite/minimail
published: "Tue, 08 Dec 2026 12:47:36 +0000"
---

# Show HN: Minimail – A Gmail client for multiple accounts and AI agents

> Nguồn: https://github.com/riseandignite/minimail · 📅 Tue, 08 Dec 2026 12:47:36 +0000

I have multiple Gmail accounts and got tired of Spark upselling me AI features. So I decided to build my own email client. It runs locally, uses my Claude Code subscription and connects to Claude/Codex when I need them. It's free and open source. How I use it: 1. All my Gmail accounts sit in one inbox 2. From time to time I ask Claude or Codex to read, draft or send something over MCP 3. Claude CLI does summaries, tags, drafts and auto-spam 4. Unsubscribe from promotions and marketing email in one click, snooze things, view mail as plain text and keep images off, so senders don't know I opened it What it can't, yet: 1. It's local, so no mobile support 2. Gmail only 3. No local models support. AI features use Claude CLI, so that text goes to Anthropic You can run a quick demo without connecting anything: "bun i && bun run demo".
If you want to use it after, you have to create a Google Cloud OAuth client to connect Gmail, takes under 5 minutes. I know that many spend hours in email every day and want to optimize/automate different things.
I see Minimail as a primitive or starting point for others to build on.
So fork it and tell your Claude/Codex what you wish your Gmail would do. Any feedback is welcome. 
Comments URL: https://news.ycombinator.com/item?id=50807502 
Points: 52 
# Comments: 33
