---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32217
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# MoE-Suika: Reusing Quantized Draft Weights for Lossless MoE Expert Offloading

> Nguồn: https://arxiv.org/abs/2612.32217 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32217v1 Announce Type: new 
Abstract: Expert offloading lets a GPU serve a mixture-of-experts (MoE) model whose weights exceed device memory, but host-to-device (H2D) transfers over PCIe can limit throughput. Some speculative offloading systems already keep a quantized copy of the model on the GPU to predict expert activations. Independent lossless codecs ignore the information this copy provides about the target weights. We present MoE-Suika, a system that reuses the resident draft as \emph{side information}. For each missing expert, the host sends only the residual information needed to recover the original weights bit for bit. MoE-Suika uses each weight's quantization code and group scale to predict its native representation. On Qwen3-30B-A3B, the compact layout uses 7.82 bits per target weight, excluding the resident draft. Cache hits avoid transfers but still require restoration. To reduce this cost, MoE-Suika provides a block-parallel layout that reduces median restoration time per Qwen3 expert from 47.4 to 10.3\,$\mu$s ($4.6\times$) on the RTX~5090. A startup probe selects a layout based on link bandwidth, cache capacity, and restoration cost. Across nine model--GPU combinations, MoE-Suika achieves \(1.07\times\)--\(1.51\times\) the complete-request throughput of the fastest baseline in each comparison.
