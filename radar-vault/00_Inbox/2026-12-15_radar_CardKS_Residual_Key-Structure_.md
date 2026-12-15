---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18124
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# CardKS: Residual Key-Structure Modeling for Long-Horizon Decisions

> Nguồn: https://arxiv.org/abs/2612.18124 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18124v1 Announce Type: new 
Abstract: Imperfect-information games require agents to make long-horizon decisions under partial observability and large, structured action spaces. In combinatorial card games, each action not only determines the immediate play but also reorganizes the remaining resources into different playable combinations. Existing methods commonly rely on learned return-based value models to score legal actions or filter candidate sets. However, learning reliable rankings from sparse, delayed rewards demands extensive self-play, and estimation bias can prematurely exclude structure-preserving actions before the downstream policy can explore them. To address this challenge, we propose CardKS, a residual-structure modeling framework for card games with large combinatorial action spaces. For each legal action, CardKS computes the directly induced residual hand and performs a bounded depth-first search with optimistic upper-bound pruning over its feasible arrangements---disjoint complete covers by legal combinations. A linear structural-value function jointly evaluates remaining group burden, preserved combination assets, and context-dependent control potential, with coefficients calibrated from human-expert decisions to retrieve a compact Top-$K$ candidate support. A candidate-conditioned Actor--Critic then encodes the information state, candidate actions, and explicit residual-structure summaries to learn long-horizon decisions via online PPO self-play. We also construct KSCB, a de-identified human-expert benchmark for GuanDan and DouDizhu, and develop KSPlay for high-throughput rule simulation and parallel evaluation. Extensive experiments across GuanDan, DouDizhu, and Gin Rummy---including equal-budget retrained structural ablations and Top-$K$ sensitivity analyses---demonstrate consistent gains over domain-specialized baselines.
