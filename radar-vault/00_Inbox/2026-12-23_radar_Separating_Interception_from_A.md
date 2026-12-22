---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31860
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Separating Interception from Adaptation in Bayesian-Optimization Initialization Curves: An Exact Finite-Pool Baseline

> Nguồn: https://arxiv.org/abs/2612.31860 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31860v1 Announce Type: new 
Abstract: Recent finite-grid experiments show that the total number of evaluations needed by Bayesian optimization can be U-shaped in the size of its random initial batch. Such a curve mixes two effects: the batch can directly contain the target or points that a later search would query, and it can change the fitted surrogate and hence the later path. We specialize a classical finite-population law into an exact order-preserving null that isolates the first effect. For a pool of N points, a unique target at rank r in an initial-batch-independent order, and a uniform size-n batch charged in full, the post-batch number of unselected predecessors is hypergeometric. The resulting expected total cost has constant nonnegative second difference 2(r-1)/[N(N-1)], so even a nonadaptive order can produce a U-shape. The family is nevertheless sharply constrained by a rank-equivalent consistency diagnostic and an early-minimum depth bound. Taking three approximate aggregates reported in recent work as point estimates, and throughout a declared nearest-display sensitivity envelope, the observed decrease exceeds the null's depth ceiling under its sampling and cost assumptions. This means at least one null assumption fails, without identifying why. We then pair frozen replay with refitted GP-UCB on deterministic finite grids and measure the adaptive residual under matched initial batches. On a matched-width two-dimensional centered objective, refitted mean total cost falls from 14.000 to 11.813 at batch size four while the exact frozen mean rises to 16.691; the paired residual is -4.753 evaluations. The result is a null model and diagnostic, not a universal initialization rule.
