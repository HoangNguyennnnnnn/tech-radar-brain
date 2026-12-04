---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03113
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Iterative Physics-Informed Corrections for PDE Solving

> Nguồn: https://arxiv.org/abs/2612.03113 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03113v1 Announce Type: new 
Abstract: Conventional single-stage physics-informed neural solvers approximate solutions to partial differential equations (PDEs) by directly optimizing a neural representation of the solution field. For challenging PDEs, however, this direct optimization can be difficult. We introduce Iterative Physics-informed Corrections (IterCorr), which constructs the solution through a sequence of refinement stages. At each stage, a corrector predicts an additive update conditioned on the current solution estimate and is trained using the governing residual. To regularize correction learning, we introduce annealed perturbations to the current solution estimate. Across four PDE benchmarks and four neural backbones, IterCorr achieves lower mean relative $L_2$ errors than single-stage physics-informed baselines trained with the same number of gradient updates. Ablation studies identify iterative corrections as the primary source of the improvement, with annealed perturbations providing additional regularization benefits.
