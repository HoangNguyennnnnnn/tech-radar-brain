---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23798
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Understanding and Enhancing the Phase-Dependent Acceleration of SAM

> Nguồn: https://arxiv.org/abs/2612.23798 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23798v1 Announce Type: new 
Abstract: Sharpness-Aware Minimization (SAM) has achieved remarkable empirical success across machine learning applications, largely attributed to its bias toward flatter minima among the set of global minimizers. However, we show that $\ell_2$-regularization, routinely used alongside SAM, can make the minimizer of the regularized objective unique, indicating that flat-minima selection cannot fully explain SAM's benefits. Instead, under a structural condition on the objective, we demonstrate that SAM accelerates the reduction of the expected objective upper bound under twice the number of gradient evaluations relative to Stochastic Gradient Descent (SGD) during the middle phase of optimization, where the optimality gap is moderately small yet non-negligible. To the best of our knowledge, this work provides the first theoretical perspective highlighting SAM's pure optimization acceleration rather than its sharpness-based generalization effects. Leveraging this insight, we propose Unnormalized and Normalized Stochastic Gradient Descent (UN-SGD), which retains this acceleration under milder theoretical assumptions while requiring only one gradient evaluation per iteration. Numerical experiments across convex and nonconvex settings confirm that UN-SGD achieves faster objective reduction than both SGD and SAM.
