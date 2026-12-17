---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23627
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Knowing How Far Is Not Knowing Which Way: Robotics Progress Ranking Model for Test-Time Steering

> Nguồn: https://arxiv.org/abs/2612.23627 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23627v1 Announce Type: new 
Abstract: Despite strong manipulation performance, generative robot policies remain vulnerable at test time to subtle sampling deviations that compound into task failure. Test-time steering mitigates these errors without retraining by rolling out candidate actions in a simulator or world model and scoring predicted futures with a progress model. However, we identify a fundamental granularity mismatch: most existing progress models estimate global trajectory advancement, yet struggle to discriminate among local candidate rollouts branching from a shared history. To bridge this gap, we introduce Robotics Progress Ranking Model (RoboPRM), an architecture-agnostic framework unifying global progress estimation with fine-grained local candidate ranking. The key to RoboPRM is to align training with test-time behavior; we therefore branch from intermediate demonstration states and perturb actions across multiple scales to synthesize counterfactual rollouts labeled by simulator subgoal outcomes. We validate RoboPRM on both a vision-language model and a lightweight video-latent Q-Former. RoboPRM improves local ranking accuracy over the best existing progress model by 15.7 points on LIBERO and, as a plug-and-play scorer, raises closed-loop success rates of diverse policies across LIBERO, LIBERO-Plus, and RoboTwin 2.0 by up to 7.2 points.
