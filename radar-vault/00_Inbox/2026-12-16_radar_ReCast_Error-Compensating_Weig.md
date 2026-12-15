---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19368
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# ReCast: Error-Compensating Weight Shaping for Ultra-Low-Bit Quantization

> Nguồn: https://arxiv.org/abs/2612.19368 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19368v1 Announce Type: new 
Abstract: Uniform weight-only quantization below 4 bits remains challenging due to the mismatch between pretrained weights and coarse quantization grids, compounded by quantization errors that accumulate across transformer blocks. We introduce ReCast, a block-wise preprocessing method that adapts weights to an existing quantizer while compensating for upstream quantization errors. Its core component, weight shaping, optimizes each block's floating-point weights to reconstruct full-precision block outputs from inputs produced by the quantized prefix. A token-balanced reconstruction loss mitigates the dominance of high-magnitude tokens, while a grid-attraction penalty promotes alignment with representable weight values. Jointly with weight shaping, prefix rescaling optimizes the quantization scales of preceding blocks while keeping their integer codes fixed, providing additional flexibility for cross-block error compensation. The shaped weights are subsequently quantized using an existing quantizer, preserving a standard uniform low-bit representation without additional inference overhead. Experiments on Llama and Qwen3 models ranging from 1.7B to 70B parameters across ternary, 2-bit, and 3-bit quantization demonstrate that ReCast achieves the best overall performance among the evaluated uniform scalar methods without end-to-end training. The proposed preprocessing substantially improves the quantization accuracy of RTN and GPTQ and yields further gains when combined with stronger learned rounding methods.
