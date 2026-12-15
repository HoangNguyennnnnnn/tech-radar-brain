---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18073
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# PivotDraft: Redrafting Beyond the First Tree in Speculative Decoding

> Nguồn: https://arxiv.org/abs/2612.18073 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18073v1 Announce Type: new 
Abstract: Under a fixed verification budget, tree-based speculative decoding trades branching width against path depth, limiting the target model to one bonus token once verification reaches a leaf. Previewing a draft tree with an intermediate proxy identifies a promising path, yet pruning existing branches cannot add tokens beyond its leaves, while redrafting within the round risks duplicate prefix-cache overhead and cascading rejections from proxy errors. To address these challenges, we introduce PivotDraft, which adds a shared-cache FP8 preview-and-redraft stage before single-pass BF16 verification. Reading the target's confirmed BF16 KV cache directly, the FP8 proxy traces a provisional trunk and predicts an in-tree or off-tree endpoint, from which the parallel block drafter expands a continuation subtree. Across five datasets (HumanEval, MBPP, GSM8K, MATH-500, and Stanford Alpaca) on Qwen3-4B and Qwen3-8B under greedy decoding and temperature-one sampling, PivotDraft raises mean acceptance length to 16.75-19.57 tokens with exact token-level equivalence to the same-width BF16 reference, achieving 7.54-13.07x end-to-end speedup over BF16 autoregressive decoding and outperforming the fastest tuned direct trees by 9.28%-13.87%.
