---
type: rss-capture
created: 2026-07-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.24253
published: "Tue, 28 Jul 2026 00:00:00 -0400"
---

# Alternative UX Extensions and Their Trade-offs for Code Completion in Pharo

> Nguồn: https://arxiv.org/abs/2607.24253 · 📅 Tue, 28 Jul 2026 00:00:00 -0400

arXiv:2607.24253v1 Announce Type: new 
Abstract: Complishon is Pharo's context-aware code completion engine, built on AST analysis, lazy candidate generation, and filter-based candidate selection. Its existing design already provides strong semantic completion, but several practical limits remain. Strict prefix matching is sensitive to small typing errors, framework prefixes often force redundant input, large completion menus are difficult to scan, and prefix-only matching does not support common camel-case abbreviations. This paper presents four extensions that address these limits: typo tolerance, implicit prefix expansion, grouped completion entries, and camel-case matching. For each extension, we describe the implementation, discuss alternative designs, and explain the trade-offs involved. The main contribution of the paper is to show that these improvements can be integrated into Complishon while preserving its modular architecture and predictable behavior.
