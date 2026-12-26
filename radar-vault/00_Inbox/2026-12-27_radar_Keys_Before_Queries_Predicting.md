---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40067
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Keys Before Queries: Predicting Key Importance for Long-Context LLM Inference

> Nguồn: https://arxiv.org/abs/2612.40067 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.40067v1 Announce Type: new 
Abstract: Long-context language-model inference is increasingly limited by the bandwidth and capacity required for the key-value (KV) cache. Many sparse-attention methods rely on the current query to determine which keys to fetch, placing selection on the critical path of attention. We present Predictive Sparse Attention (PSA), a post-training method that predicts which keys to fetch before the query is available. PSA uses the pre-softmax attention scores of one layer to predict those of the next, allowing the GPU to prefetch selected keys from host memory while the previous layer is still executing. Small predictors trained on 16K-token windows generalize to contexts of up to 128K tokens without changing the language model's weights. On Gemma 4 31B at a 32K context on one H100, PSA with the KV cache in host memory achieves $1.6\times$ the best decoding throughput of dense attention with the cache in GPU memory, while keeping average scores on RULER and HELMET within 1.2 points of dense attention.
