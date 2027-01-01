---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.49296
published: "2027-01-01T00:00:00.000Z"
signal: hf 9
---

# Dropout Forcing: Unbiased Historical Regularization for Minute-Scale Video Generation

> Nguồn: https://arxiv.org/abs/2612.49296 · 📅 2027-01-01T00:00:00.000Z

👍 9 (Hugging Face Daily Papers) · code: https://github.com/Zanue/Dropout-Forcing — Autoregressive video generators rely on previously generated frames to maintain temporal continuity, yet this cached history also propagates generation errors into future predictions. To prevent models from over-relying on imperfect history, we introduce \ours{}, a simple historical regularization method for long-horizon video generation. Directly dropping a fixed subset of historical key-value (KV) tokens during training fails in practice: keeping the mask fixed across denoising steps permanently excludes the same historical tokens, while removing keys alters the softmax denominator and biases attention weights. To overcome both issues, resamples random masks at each denoising step and replaces KV dropping with unbiased historical value dropout. It keeps all keys intact in the softmax to preserve original attention weights while applying standard inverted dropout exclusively to historical values, thereby preserving the expected attention output. Furthermore, we find that a model trained this way becomes naturally robust to incomplete history, allowing us to directly drop historical KV tokens at inference to both accelerate generation and further boost performance. Across Self Forcing, Causal Forcing, and LongLive, consistently improves visual quality, motion dynamics, and temporal stability at 60- and 240-second horizons, while reducing per-chunk inference latency by 11.1\%.
