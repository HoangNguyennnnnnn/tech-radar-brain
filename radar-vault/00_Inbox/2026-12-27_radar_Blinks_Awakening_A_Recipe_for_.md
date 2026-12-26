---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40504
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Blink's Awakening: A Recipe for Fast Static Embedding Models

> Nguồn: https://arxiv.org/abs/2612.40504 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.40504v1 Announce Type: new 
Abstract: Static embedding models represent a text as the mean of its token vectors. With no attention or feed-forward layers, they are orders of magnitude faster than transformer encoders while retaining strong retrieval and similarity performance. We present three static models: blink-8M (English, 7.7M parameters), blink-multilingual-64M (100+ languages, 64.0M parameters), and blink-code-16M (code retrieval, 16.0M parameters), all trained with the same recipe. For each model, we train a domain-specific greedy tokenizer, initialize the embeddings via teacher lookup with PCA and SIF weighting, distill sentence embeddings from a transformer teacher, train contrastively with in-batch and domain-matched hard negatives, and, finally, use model averaging. Across all three domains, the resulting models outperform existing similar-sized static embeddings on a variety of tasks. We also report cross-domain ablations examining which design choices transfer across modalities.
