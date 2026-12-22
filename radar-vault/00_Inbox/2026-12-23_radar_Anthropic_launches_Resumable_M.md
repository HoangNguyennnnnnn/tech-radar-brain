---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/anthropic-launches-resumable-messages-beta-for-long-api-responses?utm_source=rss
published: "Tue, 22 Dec 2026 18:22:05 GMT"
---

# Anthropic launches Resumable Messages beta for long API responses

> Nguồn: https://digestai.news/story/anthropic-launches-resumable-messages-beta-for-long-api-responses?utm_source=rss · 📅 Tue, 22 Dec 2026 18:22:05 GMT

Resumable Messages lets Claude continue an interrupted turn instead of regenerating the assistant response. 
Anthropic bills every resumed request and counts replayed output as input so costs accumulate across a turn. 
Developers must build turn-level orchestration because SDKs and batch APIs do not support resumption. 
Anthropic launched Resumable Messages in beta on December 22, 2026. The feature lets developers continue an interrupted Claude response after an output cap or server timeout, rather than restarting the assistant turn. Access is enabled through the resumption-2026-10-08 beta header. Interruptions such as the maxtokens cap, server timeout, or pauseturn during tool execution produce a resumption token that expires 24 hours later. Under Anthropic's pricing rules, every request in a resumed turn is billed, and replayed output is counted as input so costs accumulate across a turn. First-party API support includes Claude Opus 4.8, Claude 5, and later models, with availability also covering AWS, Google Cloud, and Microsoft Foundry. Anthropic's software development kits do not yet expose resumption or servertimeoutminutes as typed fields, requiring developers to pass undocumented parameters and build custom orchestration. 
Sources: Unite.AI
