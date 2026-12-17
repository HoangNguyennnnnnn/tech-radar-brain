---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23595
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Residual Geometry as a Diagnostic for Hidden Failure Modes in Fast Language Model Compression

> Nguồn: https://arxiv.org/abs/2612.23595 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23595v1 Announce Type: new 
Abstract: Low-bit quantization is usually judged by whether the compressed model still works: perplexity, output KL, downstream accuracy, or layer reconstruction error. These metrics are useful, but they can hide which part of the internal computation was preserved. We study 4-bit language-model compression by decomposing each transformer layer update into a teacher-fixed predictable drift and a drift-subtracted residual. On Llama-3.1-8B with NF4 quantization, moving the quantized residual toward the corresponding full-precision teacher residual reduces teacher-to-model output KL, while removing, shuffling, or randomizing the residual sharply worsens it. The same intervention improves teacher-faithful multiple-choice distributions on PIQA and ARC-Easy. Finally, low-frequency modes of a teacher-residual graph recover part of the oracle correction gain, suggesting that residual-update structure is a useful target for future compression methods.
