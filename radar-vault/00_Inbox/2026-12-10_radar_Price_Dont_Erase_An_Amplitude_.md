---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14305
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization

> Nguồn: https://arxiv.org/abs/2612.14305 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14305v1 Announce Type: new 
Abstract: Standard transformers normalize each token independently at the block input, discarding amplitude information by projecting tokens onto a fixed-radius hypersphere. We demonstrate that this de facto industry standard is a degenerate, silently expensive corner of a broader design space. Erasing amplitude at the read leaves it unpriced by the training loss, so the optimizer parks an unbounded activation outlier at a structural fixed point of causal attention. Our survey of public checkpoints up to 32B parameters finds these outliers in every model that leaves the residual write unnormalized, while every model that constrains it stays below that range. They are precisely what causes naive low-bit quantization to collapse. Crucially, we show the pathology is separable from attention's functional requirements: quantization failure is driven by the outlier's extreme amplitude, not by the attention its position receives. To address this, we price amplitude rather than discarding it. We introduce a one-parameter amplitude budget that generalizes per-token normalization, recovering standard normalization as its zero-amplitude limit; its interior is a parameter-free, strictly causal normalizer that suppresses outlier formation. Consequently, models trained with our budget survive naive per-tensor INT8 quantization on real integer kernels, up to 0.78B parameters, where standard baselines collapse, while holding the residual stream at several times the baseline's effective rank. Our approach keeps the attention the sink receives, adds no parameters and negligible compute, and modestly improves pre-training loss.
