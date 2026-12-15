---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17781
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# On Action-Component Subset Ratios in PPO for Factored Action Spaces

> Nguồn: https://arxiv.org/abs/2612.17781 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17781v1 Announce Type: new 
Abstract: Reinforcement learning policies over factored action spaces select joint decisions through multiple interdependent action components. In such spaces, Proximal Policy Optimization (PPO) may form its importance ratios over the full joint action or individual factors. Far from a benign implementation detail, this choice determines both which policy the surrogate actually optimizes and how importance-ratio variance scales with the number of action components. Joint-ratio PPO remains faithful to the deployed policy but can become unstable as the number of components grows. Single-component ratios are lower-dimensional but optimize a different target. We show that component-subset-ratio objectives are exact importance-sampling surrogates for mixtures of valid hybrid policies, each using the updated policy on one subset of action components and the behavior policy on the remaining components. This interpretation recovers single-component-ratio PPO and generalizes it to arbitrary partitions and mixture weights. Our analysis exposes a two-step improvement path from the behavior policy to the hybrid mixture and then to the deployed policy, revealing a distinct mixture-to-deployed transfer divergence. To study the practical relevance of this divergence, we use a simple transfer reweighting of subset contributions, termed Mixture-Transfer Weighting (MTW). On Lifelong Multi-Agent Path Finding with up to 50 action components, joint ratios perform best with few components, whereas single-component ratios achieve the best final performance on the larger instances. Observed improvements from the addition of MTW provide empirical evidence that accounting for mixture-to-deployed transfer can benefit subset-ratio objectives.
