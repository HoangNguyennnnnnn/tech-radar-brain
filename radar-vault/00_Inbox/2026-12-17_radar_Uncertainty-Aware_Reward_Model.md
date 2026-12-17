---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23790
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Uncertainty-Aware Reward Modeling for Partial Label Disambiguation

> Nguồn: https://arxiv.org/abs/2612.23790 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23790v1 Announce Type: new 
Abstract: Partial Label Learning (PLL) addresses the challenging scenario where each training instance is associated with a set of candidate labels, among which only one is correct. Existing methods typically rely on heuristic disambiguation strategies or iterative label refinement, which are prone to error accumulation and often lack reliable uncertainty estimation. To address these limitations, we propose a novel uncertainty-aware reward modeling for partial label disambiguation (UA-PLL), which formulates label selection as a single-step decision-making problem under uncertainty. Specifically, we model the classifier as a Dirichlet-based policy network, enabling principled uncertainty quantification via evidential deep learning. Instead of performing deterministic label disambiguation, our method leverages an Actor-Critic architecture to adaptively select candidate labels for high-uncertainty instances through stochastic policies, thereby mitigating error propagation. To further guide the learning process, we design a unified reward mechanism that combines belief evolution, capturing information gains during prediction updates, and preference-aware evidence, which enforces consistency with partial label constraints while penalizing conflicting predictions. Furthermore, we introduce a KNN-based label refinement module that maximizes mutual information to exploit semantic correlations among instances, enhancing local structural consistency and improving robustness to noisy candidate labels. Finally, we provide theoretical analysis on convergence and bias reduction, and extensive experiments demonstrate the effectiveness and robustness of UA-PLL across diverse PLL scenarios.
