---
type: rss-capture
created: 2026-12-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/google-releases-spannercg-to-cut-coding-agent-token-usage-by-up-to-50?utm_source=rss
published: "Sat, 19 Dec 2026 16:58:16 GMT"
---

# Google releases SpannerCG to cut coding agent token usage by up to 50%

> Nguồn: https://digestai.news/story/google-releases-spannercg-to-cut-coding-agent-token-usage-by-up-to-50?utm_source=rss · 📅 Sat, 19 Dec 2026 16:58:16 GMT

Google open-sourced SpannerCG, an MCP tool that builds repository code graphs in Spanner. 
Internal tests show coding agents using SpannerCG consume up to 50% fewer tokens and 65% fewer tool calls. 
The tool supports MCP-compatible coding systems including Claude Code, Google Antigravity, and OpenAI Codex. 
Google software engineer Charlie Qian and group product manager Piyush Mathur introduced Spanner code graph (SpannerCG), an open-source code-graph indexer and Model Context Protocol (MCP) tool. The utility builds repository code graphs stored in Google Spanner, allowing AI agents to navigate large codebases via deterministic search and graph traversals instead of full-file reads and grep commands. According to Google's internal A/B benchmarks across multi-file repositories, SpannerCG reduces coding agent token consumption by up to 50% and cuts tool calls by up to 65%. The authors noted that token savings varied depending on repository structure, programming language, model reasoning effort, and agent output limits. The system targets agents such as Claude Code, Google Antigravity, and OpenAI Codex. The tool is designed to run repository parsing locally or within CI/CD pipelines, storing structural graph metadata in customer-managed Spanner instances. Developers can connect MCP-compatible agents using an open-source command-line tool, while individual developers can test it locally using SpannerOmni Developer edition for 90 days. 
Sources: cloud.google.com
