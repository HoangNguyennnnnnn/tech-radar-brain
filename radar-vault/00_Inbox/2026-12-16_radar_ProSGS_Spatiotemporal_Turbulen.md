---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19157
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# ProSGS: Spatiotemporal Turbulence Generation via Probabilistic Subgrid-Scale Closure

> Nguồn: https://arxiv.org/abs/2612.19157 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19157v1 Announce Type: new 
Abstract: Existing diffusion-based approaches for physical modeling often produce overly smooth turbulent flow fields with degraded fine-scale structures. A resolved turbulent flow can admit many plausible fine-scale realizations, making their generation particularly challenging. To address this, we propose ProSGS, a physics-guided diffusion framework that reformulates subgrid-scale (SGS) closure as a physics-aligned generative process. ProSGS uses hierarchical large eddy simulation (LES) filtering as the primary forward degradation, defining resolved-flow targets at successive scales. The reverse process progressively reconstructs unresolved SGS structures from coarse representations, enabling high-fidelity spatiotemporal flow generation. The filtered targets support physics-informed regularization at each scale during training, helping preserve spectral, vortical, and dissipative structures. Across realistic flow benchmarks, ProSGS ranks among the leading methods on most pointwise and physical-fidelity metrics. It also achieves the lowest Jensen--Shannon distance to the observed flow distributions on most statistical comparisons.
