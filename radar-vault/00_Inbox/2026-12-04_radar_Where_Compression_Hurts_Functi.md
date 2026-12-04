---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03270
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization

> Nguồn: https://arxiv.org/abs/2612.03270 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03270v1 Announce Type: new 
Abstract: Selecting layer-wise precision in mixed-precision post-training quantization requires a surrogate for the damage induced by each candidate compression action. We study this problem in the function space of the pretrained network by propagating the \emph{actual} quantization direction $\Delta W_{l,a}$ through the logit Jacobian and measuring the first-order response $J_l\Delta W_{l,a}$ under Euclidean output geometry. This compression-direction sensitivity is label-independent once calibration inputs are fixed, and the retained tangent vectors support both additive scoring and explicit first-order interference analysis. Across three CNNs and a DeiT-Tiny transformer, the scores strongly rank realized compression damage, while the value of tangent interference is architecture-dependent. Exact isolated output-difference vectors show that preserving response direction is useful independently of JVPs, and controlled INT4/INT3/INT2 experiments expose a clear validity boundary: first-order fidelity is high at INT4, remains strong for viable INT3 substitutions, and deteriorates toward INT2. Exact-budget full-validation allocations further show that higher global rank correlation does not imply uniformly better constrained decisions. These results position first-order function-space sensitivity as a reusable diagnostic and allocation signal with an empirically characterized local regime, rather than as a universally dominant or computationally cheaper proxy.
