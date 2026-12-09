---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13263
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# VoxNexus-MT-0.6B: Compact Multilingual Translation from Structural Compression to Ultra-Low Bits

> Nguồn: https://arxiv.org/abs/2612.13263 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.13263v1 Announce Type: new 
Abstract: We present VoxNexus-MT-0.6B, a compact encoder-decoder model for direct translation across 33 languages and script variants. Structural compression, direction-aware multilingual supervision, and complementary supervised and reward-based refinement yield strong many-to-many translation with 631 million parameters. On matched language subsets of FLORES and WMT24++, the model outperforms the evaluated mainstream open-source translation models with up to 2B parameters on aggregate COMETKiwi-XXL, XCOMET-XXL, and MetricX-24-XL scores. Quantization-aware training produces two compact deployment variants: Q4_0, which closely approaches BF16 translation quality, and SPT1 (Sparse-Pair Ternary 1-bit), a novel mixed-precision format with 1.016-bit MLP weights that preserves much of the model's translation quality under extreme compression. We report translation quality, storage tradeoffs, and single-thread mobile inference performance.
