---
type: rss-capture
created: 2026-07-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://systima.ai/blog/claude-code-vs-opencode-token-overhead
published: "Sun, 12 Jul 2026 18:25:51 +0000"
---

# Claude Code sends 33k tokens before reading the prompt; OpenCode sends 7k

> Nguồn: https://systima.ai/blog/claude-code-vs-opencode-token-overhead · 📅 Sun, 12 Jul 2026 18:25:51 +0000

This started based off of a hunch. We usually use OpenCode, but were 'forced' to use Claude Code for a while due to issues with Meridian. In that time, we saw the usage meter rise much, much more quickly than when using OpenCode. This was the initial anecdotal evidence, but we undertook this small study to collect empirical data: We added logging between the agentic coding tool (Claude Code and OpenCode) and Anthropic's endpoint, and captured all requests (and the returned usage blocks). With one caveat (toward the end of the post) we found unambiguously that Claude Code was far more inefficient in terms of its cache strategy and its harness token usage than OpenCode. 
 Comments URL: https://news.ycombinator.com/item?id=48883275 
 Points: 416 
 # Comments: 233
