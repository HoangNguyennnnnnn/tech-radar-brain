---
type: rss-capture
created: 2026-10-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.38198
published: "Fri, 02 Oct 2026 00:00:00 -0400"
---

# FlashDiffusion: Fused Tiled Kernel Spectral Decomposition

> Nguồn: https://arxiv.org/abs/2609.38198 · 📅 Fri, 02 Oct 2026 00:00:00 -0400

arXiv:2609.38198v1 Announce Type: new 
Abstract: Diffusion maps, and kernel methods more generally, provide an interpretable nonlinear spectral representation basis for geometric learning. In the geometric limit, small bandwidth, these matrices tend to be high rank and thus require materializing dense Gaussian kernels requires $O(N^2)$ memory. We introduce FlashDiffusion, a matrix-free method that evaluates dense Gaussian kernel blocks in fused GPU tiles and couples the eigensolver to an empirical $\beta$-flow that selects the finite-sample resolution scale. A continuation over sample size and bandwidth warm-starts increasingly expensive spectral solves from coarser resolutions.
