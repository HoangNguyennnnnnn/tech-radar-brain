---
type: rss-capture
created: 2026-07-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.20435
published: "Fri, 24 Jul 2026 00:00:00 -0400"
---

# Making Open-Source Text LLM Watermarks Durable Against Merging

> Nguồn: https://arxiv.org/abs/2607.20435 · 📅 Fri, 24 Jul 2026 00:00:00 -0400

arXiv:2607.20435v1 Announce Type: new 
Abstract: Open-source LLMs (OSMs)arereaching near state-of-the-art performance, prompting prior works to trace the text they generate by embedding text watermarking algorithms directly into their weights. Yet, OSMs are subject to post-training modifications, which has been shown to remove the watermark. Model merging in particular, a prominent method used for combining expert knowledge and preventing catastrophic forgetting, strongly removes such OSM watermarks. A key question is how to enable OSM watermarks that survive subsequent merging. In this work, we show for the first time how to design an OSM watermark that is durable against model merging. We propose Merge-Adversarial Training, an adversarial training algorithm to distill text watermarks into model weights while being robust to subsequent model merging. Our approach consistently outperforms all baselines (e.g. with SLERP up to +51 percentage points (pp) TPR@1%FPR with +25 pp on average) while preserving downstream capabilities. We also for the first time evaluate OSM watermarks against realistic merge scenarios, representing common use-cases such as combining expert capabilities or preventing catastrophic forgetting, and with 3 prominent merging algorithms. More broadly, our findings suggest that adversarial training is a reliable approach for increasing OSM watermark durability against post-training modifications.
