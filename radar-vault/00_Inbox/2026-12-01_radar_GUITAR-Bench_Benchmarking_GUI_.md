---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35635
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# GUITAR-Bench: Benchmarking GUI Agents for Oracle-Free Traversal Testing with Synthesized Defects

> Nguồn: https://arxiv.org/abs/2611.35635 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35635v1 Announce Type: new 
Abstract: As LLM-based coding agents become increasingly capable of generating visual interactive applications, the bottleneck shifts from code generation to verification. Accordingly, verification moves beyond code-level tests, as many defects surface only through GUI interactions. This underscores the need for \emph{GUI traversal testing}, which explores applications through their GUIs and reports defective behaviors. With strong visual reasoning ability, VLM-powered GUI agents offer a promising approach to this task. However, existing GUI-agent benchmarks evaluate either navigation capability with task instructions or verification capability given specified test oracles, leaving the capabilities required for GUI traversal testing largely unmeasured. We therefore introduce GUITAR-Bench, a benchmark for evaluating GUI agents on the efficient exploration and oracle construction required by this task. We propose a novel defect synthesis pipeline designed to satisfy three requirements: realism, low cost, and reliability. The pipeline mines reusable defect patterns from 3k+ real bug fixes to improve realism, automatically synthesizes defects to reduce human effort, and validates the resulting symptom through differential replay to ensure reliability. The released benchmark contains 20 web apps and 95 verified GUI defects. Our evaluation reveals substantial variation among agents using popular models, with recall ranging from 6.3\% to 72.6\%. Even the strongest agent, Claude Code backed by Opus 5.5, misses 27.4\% of the defects, showing that traversal testing with GUI agents remains far from solved.
