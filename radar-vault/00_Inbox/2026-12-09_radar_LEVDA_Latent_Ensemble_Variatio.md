---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2602.19406
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# LEVDA: Latent Ensemble Variational Data Assimilation via Differentiable Dynamics

> Nguồn: https://arxiv.org/abs/2602.19406 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2602.19406v2 Announce Type: replace 
Abstract: Long-range geophysical forecasts are fundamentally limited by chaotic dynamics and numerical errors. While data assimilation can mitigate these issues, classical variational smoothers require computationally expensive tangent-linear and adjoint models. Conversely, recent efficient latent filtering methods often enforce weak trajectory-level constraints and assume fixed observation grids. To bridge this gap, we propose Latent Ensemble Variational Data Assimilation (LEVDA), a nonlinear ensemble-space variational smoother that operates in the low-dimensional latent space of a pretrained differentiable neural dynamics surrogate. By performing four-dimensional ensemble-variational optimization within an ensemble subspace, LEVDA jointly assimilates states and unknown parameters without adjoint code or auxiliary observation-to-latent encoders. Leveraging the fully differentiable, continuous-in-time-and-space nature of the surrogate, LEVDA accommodates highly irregular sampling at arbitrary spatiotemporal locations. Across three challenging geophysical benchmarks, LEVDA matches or outperforms state-of-the-art baselines under severe observational sparsity while providing improved uncertainty quantification. Simultaneously, it achieves substantially improved assimilation accuracy and efficiency compared to alternative smoothing methods. Code is available at https://github.com/ps789/levda.
