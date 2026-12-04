---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03654
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Dynamic Subsidy Allocation with Budget-Feasible Stochastic Policies and Reliable Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.03654 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03654v1 Announce Type: new 
Abstract: Online marketplaces increasingly rely on subsidy allocation as a key mechanism to regulate marketplace dynamics, stimulate participation, and improve service efficiency. In ride-hailing platforms, allocating a shared subsidy budget across heterogeneous cities and time periods requires sequential decisions, where current incentives affect both immediate marketplace outcomes and future resource availability. Such decisions are challenging because large-scale online experimentation is costly and existing reinforcement learning methods may require additional constraint handling or exploit inaccurate simulator predictions. We propose SAC-SA, a reliable reinforcement learning framework for dynamic subsidy allocation under shared budget constraints. SAC-SA introduces a reserve-gated Beta-Dirichlet actor that decomposes each subsidy decision into how much budget to spend and where to allocate it, generating feasible actions by construction without post-hoc projection. To improve policy reliability under limited feedback, SAC-SA learns an uncertainty-aware simulator from historical interaction logs, performs pessimistic policy optimization, and iteratively refines the simulator and policy with limited target-environment interactions. Across the fully synthetic benchmark, the real-data-calibrated semi-synthetic benchmark, and the public-grid-calibrated city-panel benchmark, SAC-SA achieves the highest mean episode net return in most settings when evaluated against operational heuristics, decision-focused optimization, and constrained RL baselines.
