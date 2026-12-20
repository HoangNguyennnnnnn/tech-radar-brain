---
type: rss-capture
created: 2026-12-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/anthropic-s-bun-1-5-adds-aot-compiler-cuts-claude-code-memory-and-cpu?utm_source=rss
published: "Sun, 20 Dec 2026 18:55:01 GMT"
---

# Anthropic's Bun 1.5 adds AOT compiler, cuts Claude Code memory and CPU by 40%

> Nguồn: https://digestai.news/story/anthropic-s-bun-1-5-adds-aot-compiler-cuts-claude-code-memory-and-cpu?utm_source=rss · 📅 Sun, 20 Dec 2026 18:55:01 GMT

Bun 1.5 adds stable ahead‑of‑time compilation for JavaScript and TypeScript 
Claude Code’s memory and CPU use dropped 40% each after AOT compilation 
Benchmarks show Express start 3.5× faster and 39% less memory; Hono start 13.5× faster vs Node.js 26 
Anthropic‑owned Bun released version 1.5, bringing ahead‑of‑time (AOT) compilation to a stable JavaScript runtime for the first time. The new compiler, which Anthropic used to power its Claude Code agent, reportedly reduced Claude Code’s memory and CPU usage by 40% each, improved startup times by 20%, and shrank the binary by 22%. Bun 1.5 also adds integrated developer tools such as Bun Check, Bun Lint, and Bun Fmt, and lets developers compile JavaScript and TypeScript apps—including their npm dependencies—into native executables. Benchmarks shared by Bun show an Express‑based app starting 3.5 times faster and using 39% less memory, while a Hono test by Albert Gao at Citi claimed a 13.5 times faster start than Node.js 26 and an 83% memory reduction. The AOT compiler does trade‑offs: once warmed up, Express handles 11% fewer requests per second and Fastify 20% fewer, with some compatibility limits. Jarred Sumner, Bun’s creator, says the move aims to keep server‑side JavaScript efficient as AI agents write more code, and hints that multithreaded support may arrive soon. 
Sources: thenewstack.io
