---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17661
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Label-Free Corrections for Embedding Routers and Decision Models

> Nguồn: https://arxiv.org/abs/2612.17661 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17661v1 Announce Type: new 
Abstract: Embedding routers send each query to the closest option, and a few options win far more often than they should. Label-free corrections re-score the options from a bank of past queries and need no labels at serving time. We test them in a pre-registered study of four intent datasets and eight encoders, extended post hoc, on development splits, to 29 later models that include LLM decision models. Without a prior, kNN smoothing added about 6 points for open encoders, and test-time template adjustment (T3A) about 8 (both exploratory). Within a dataset, the gain grew with the number of options, as pre-registered, and roughly in step with the raw router's error (post hoc). Balancing corrections, which even out how often each option is picked, backfire on skewed traffic: in a controlled study, Sinkhorn lost about 19 points once the busiest intent drew 16-27 times the mean share. Given the traffic prior as its target, it kept gaining at every skew level (exploratory). Most pre-registered predictions about hubs themselves failed. When the prior is unknown, subtracting the mean query embedding is the conservative default, though it too loses under strong skew. Code and results: https://github.com/BjBodner/label-free-router-corrections
