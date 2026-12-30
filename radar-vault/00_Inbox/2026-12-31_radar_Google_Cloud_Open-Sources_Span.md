---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/google-cloud-open-sources-spannercg-code-graph-for-coding-agents?utm_source=rss
published: "Wed, 30 Dec 2026 18:15:29 GMT"
---

# Google Cloud Open-Sources SpannerCG code graph for coding agents

> Nguồn: https://digestai.news/story/google-cloud-open-sources-spannercg-code-graph-for-coding-agents?utm_source=rss · 📅 Wed, 30 Dec 2026 18:15:29 GMT

Google Cloud open‑sourced SpannerCG, a code‑graph tool for AI coding agents. 
Google claims up to 50% fewer tokens and 65% fewer tool calls in internal tests. 
Shared Spanner Enterprise deployment costs about $1.23 per node‑hour (~$898/month). 
Google Cloud released SpannerCG, an open‑source code‑graph indexer that AI coding agents can query instead of scanning files. The tool stores symbols, calls and references in Google Spanner and aims to reduce the token and tool‑call overhead that agents typically incur, which the company says can be 40%‑60% of a session. In internal tests Google reported up to 50% fewer tokens and up to 65% fewer tool calls, though independent evaluations showed mixed results, with some tasks seeing token increases of up to 79%. SpannerCG version 0.1.19 supports 34 languages and runs via a Node.js CLI, either on Spanner Enterprise or on a local Docker‑based Spanner Omni instance. The shared‑database setup costs $1.23 per node‑hour in Iowa, roughly $898 for a full‑month on a single node, while the Omni option is free for non‑production use. Independent testers measured modest token savings on a few repositories but also noted higher token usage on others, highlighting that benefits vary by codebase and agent configuration. 
Sources: MarkTechPost
