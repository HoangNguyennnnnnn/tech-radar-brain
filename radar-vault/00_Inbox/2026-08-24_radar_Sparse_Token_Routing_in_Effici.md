---
type: rss-capture
created: 2026-08-24
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.20632
published: "Mon, 24 Aug 2026 00:00:00 -0400"
---

# Sparse Token Routing in Efficient Transformers

> Nguồn: https://arxiv.org/abs/2608.20632 · 📅 Mon, 24 Aug 2026 00:00:00 -0400

arXiv:2608.20632v1 Announce Type: new 
Abstract: Efficient-transformer research often motivates token pruning and adaptive computation with the claim that not all tokens require equal computational effort. We test this claim end to end using SEWN, a two-stream Transformer that routes tokens through either lightweight or full-capacity processing using a learned gate. Across our experiments, routing introduces negligible accuracy change relative to parameter-matched baselines, while the gate's token-importance signal depends critically on how it is learned. A static lexicon-seeded prior fails a counterfactual faithfulness test on BoolQ, whereas a fully contextual gate achieves highly significant separation ($p < 10^{-10}$) on both evaluated tasks without changing task accuracy.
