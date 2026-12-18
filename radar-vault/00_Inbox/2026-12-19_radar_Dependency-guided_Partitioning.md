---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28082
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Dependency-guided Partitioning and Scheduling for Accelerating Vision-Language-Action Inference

> Nguồn: https://arxiv.org/abs/2612.28082 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28082v1 Announce Type: new 
Abstract: Diffusion-based vision-language-action (VLA) models incur substantial computation and data movement during iterative action generation, challenging real-time robot control. Identifying reusable computation across these iterations is difficult because reuse boundaries depend on model-specific attention and conditioning mechanisms. We introduce VLA-DPS, a dependency-guided partitioning and scheduling framework for accelerating VLA inference without approximating the original computation. Starting from annotated inputs, VLA-DPS propagates dependencies through a captured dataflow graph to extract reusable and atomic subgraphs, minimizing redundancy as well as enhancing pipeline flexibility. Its runtime manages boundary tensors and overlaps subgraph execution while preserving the original intermediate and output values. Evaluated on LIBERO and DROID, VLA-DPS achieves average amortized inference speedups of 1.82$\times$, 1.73$\times$, and 1.45$\times$ for GR00T-N1.6, GR00T-N1.7, and $\pi_{0.5}$, respectively.
