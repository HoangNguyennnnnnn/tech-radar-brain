---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12483
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# CABO: Complexity-Aware Bayesian Optimization for Data-Driven Controller Structure Selection

> Nguồn: https://arxiv.org/abs/2612.12483 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12483v1 Announce Type: new 
Abstract: The performance of iterative learning control (ILC) with basis functions strongly depends on the selection of the feedforward model structure. In particular, the choice of model order introduces a trade-off between tracking accuracy and numerical conditioning. Underparameterized models lack expressiveness, while overparameterized models lead to ill conditioning and unstable learning. This paper proposes a data driven approach for automatic model order selection in basis function ILC using Bayesian optimization (BO). The model order is treated as a discrete design variable, and a complexity aware cost function is introduced to balance tracking performance and numerical robustness. The proposed method, referred to as complexity-aware BO (CABO), integrates ILC for parameter optimization and BO for structure selection, enabling efficient exploration of the discrete model space. Simulation results on a two-mass system demonstrate that CABO successfully identifies an appropriate model structure, improves tracking performance, and remains stable at noise levels where overparameterized models diverge. The results highlight the effectiveness of combining data-driven learning with probabilistic optimization for structure selection in ILC.
