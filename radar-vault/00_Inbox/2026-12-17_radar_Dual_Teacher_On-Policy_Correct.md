---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23617
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Dual Teacher On-Policy Correction for Multi-Image Fine-Tuning

> Nguồn: https://arxiv.org/abs/2612.23617 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23617v1 Announce Type: new 
Abstract: Visual storytelling and product presentation rely on coherent image sets that preserve subject identity across diverse scenes and viewpoints. However, independent sampling from single-image generators often leads to identity drift and poor cross-output consistency. To address this issue, we propose an SFT-OPD framework that adapts pretrained image generators to produce multiple outputs through joint denoising. We first learn cross-image dependencies through supervised fine-tuning (SFT) on high-quality real-world image groups. We propose reference dropping to promote information exchange among noisy outputs and select a suitable reference RoPE offset to reduce positional bias while preserving reference fidelity. Despite these gains, multi-image SFT can shift the model away from its pretrained single-image distribution and degrade foundational capabilities. To mitigate this shift, we introduce dual-teacher on-policy distillation (OPD), integrating the generation prior of a frozen single-image base teacher with the consistency knowledge of an evolving multi-image teacher initialized from SFT. The teachers provide noise-dependent supervision on the same student-generated states. Experiments with Qwen-Image-Edit-2511 and Qwen-Image-2.1 on human- and object-reference benchmarks demonstrate improved cross-output consistency while largely preserving the base models' foundational capabilities.
