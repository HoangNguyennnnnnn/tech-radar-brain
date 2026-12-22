---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32859
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Density-Aware Policy Adaptation for Reference-Guided Whole-Body Loco-Manipulation

> Nguồn: https://arxiv.org/abs/2612.32859 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32859v1 Announce Type: new 
Abstract: Whole-body loco-manipulation represents a core capability of embodied agents, particularly for humanoid robots across diverse real-world applications. Existing approaches that leverage human-object interaction (HOI) data as motion priors or references primarily rely on observed human and object motions, while physical object properties that are critical to manipulation, such as density, are typically not directly observable from the data. When object density varies, the control policy must adapt to the resulting interaction dynamics, while the original HOI reference may become incompatible with the changed physical conditions. To address these challenges, we propose DAPR, a density-aware policy adaptation framework for reference-guided whole-body loco-manipulation. DAPR first infers object density online from recent interaction history and leverages the inferred density to condition a reference-guided base policy. The framework then learns body-region-wise reference reliance from counterfactual rollouts to guide a residual policy in selectively adapting whole-body behavior. Experiments across multiple HOI tasks and densities show that DAPR outperforms recent humanoid control baselines, domain randomization, and the oracle density-conditioned policy. Overall, these results demonstrate the benefit of jointly adapting whole-body behavior and body-region-wise reference reliance.
