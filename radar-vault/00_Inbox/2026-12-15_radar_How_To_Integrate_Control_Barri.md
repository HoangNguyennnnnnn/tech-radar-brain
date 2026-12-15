---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17736
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# How To Integrate Control Barrier Functions into Reinforcement Learning for Safe Robot Navigation: A Comparative Study

> Nguồn: https://arxiv.org/abs/2612.17736 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17736v1 Announce Type: new 
Abstract: Reinforcement learning (RL) provides a flexible framework for robot navigation by learning long-horizon behaviors that balance multiple task objectives. However, goal reaching and collision avoidance are naturally conflicting objectives, and it remains unclear where and how safety constraints should be integrated into the learning process. Control Barrier Functions (CBFs) provide a principled framework for enforcing safety, but existing works typically evaluate only a subset of CBF-RL integration strategies and performance metrics. To address this gap, we present a comparative study of CBF integration for robot navigation, including CBF-based reward penalties, environment-level safety filtering, differentiable policy-level filtering, and augmented variants that penalize filter intervention. We evaluate six framework families in densely cluttered obstacle environments across training efficiency, convergence, task performance, safety, filter reliance, and trajectory smoothness. Our results show that no integration strategy uniformly dominates across all metrics and that relative performance depends strongly on the conflict between goal reaching and safety. Vanilla PPO provides the highest sample and wall-clock efficiency but is sensitive to high safety penalties, while environment-level filtering provides a competitive compromise between task performance, safety, and seed consistency. Finally, when examined without the safety filter, evaluation shows that policies trained with safety filters can learn actions that require less intervention but remain heavily dependent on the filter.
