---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18243
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Imagine Beyond, Plan the Next: Future-Context Planning with Latent World Models

> Nguồn: https://arxiv.org/abs/2612.18243 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18243v1 Announce Type: new 
Abstract: Latent world models support visual planning by predicting action consequences in compact representation spaces. In long-horizon tasks, longer action-conditioned rollouts accumulate model error, while matching a distant goal over a short horizon provides insufficient guidance for intermediate behavior. To guide planning with latent world models toward long-horizon task completion, we propose Future Context Planning (FCP), which uses predicted future context to generate locally executable subgoals consistent with subsequent task progress. A Future Context Generator jointly predicts sparse later states, and an independent Future-Guided Subgoal Solver holds them fixed to condition every velocity update that generates the next target. The frozen world model scores candidate action sequences against this target to select local actions. Observation feedback updates both stages after execution. Across six simulated manipulation and navigation settings, readout analyses show the predictive utility of future context, structural comparisons support decomposed solving, and executed trajectories connect these improvements to subsequent progress and task completion. For manipulation, FCP-Generated improves Scene2 success from 48.67% with SAGE, the strongest evaluated existing baseline, to 70.67%. For navigation on FourRoom at H = 100, FCP-True achieves 100% success compared with 26% for H-JEPA. FCP completes 39 of 50 physical PushT trials.
