---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31654
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Continuously-Augmented Hybrid Masked Diffusion Model for Data Imputation

> Nguồn: https://arxiv.org/abs/2612.31654 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31654v1 Announce Type: new 
Abstract: Missing data is pervasive in real-world datasets, arising from sensor failures, image occlusions, and incomplete reporting. Completing such datasets requires generating plausible values for the missing entries conditioned on the observed ones, while preserving the observations exactly. Recent Gaussian diffusion imputers reconstruct missing values by progressively removing noise, with observed-value consistency handled through conditional training or sampling-time corrections such as clamping, projection, and repainting. Masked diffusion instead learns to fill masked entries from available context, directly reflecting the imputation task. To leverage this inductive bias for imputation, we introduce Continuously-Augmented Hybrid Masked Diffusion (CAHMD), a masked diffusion framework for hybrid data whose conditional sampler leaves observed coordinates unchanged by construction. CAHMD extends masked diffusion beyond purely discrete data by attaching coordinate-wise auxiliary continuous latents to masked entries, providing a denoising channel before values are revealed. When training data are partially observed, we also introduce observed-mask gating, an observed-data masked reconstruction principle that uses available entries as pseudo-missing targets and avoids repeated EM-style imputation steps. Across tabular, image, and image-caption benchmarks, CAHMD gives a strong reconstruction-perception-efficiency trade-off while reducing the training cost of EM-style self-imputation and the inference cost of repainting-style inner loops.
