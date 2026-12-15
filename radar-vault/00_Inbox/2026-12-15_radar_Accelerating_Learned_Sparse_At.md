---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17562
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Accelerating Learned Sparse Attention via Low-bit Indexing with Grouped Execution and Refinement

> Nguồn: https://arxiv.org/abs/2612.17562 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17562v1 Announce Type: new 
Abstract: Sparse attention limits attention computation to selected tokens, but its indexer can still require an expensive search over the full prefix. We present \textsc{LIGER}, an indexer that targets the distinct bottlenecks of prefill and decode. During prefill, low-bit scoring with query and head grouping makes expanded candidate pools affordable; per-query refinement then uses native indexer scores. During decode, low-bit score bins accelerate selection while retaining native FP8 scoring. Operand reuse, shared candidate storage, and kernel fusion reduce memory traffic. On DeepSeek-V3.2 at 128K context, \textsc{LIGER} achieves $6.74\times$ prefill-selector speedup with $98.34\%$ retrieval recall and up to $1.67\times$ end-to-end speedup. Evaluations on DeepSeek-V3.2 and GLM-5.2 show broadly preserved downstream quality, with most metrics dropping by under one percentage point.
