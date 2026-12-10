---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14277
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# ReaDMi: Task-Aware Optimization of Reasoning Data Mixtures for Large Language Model Post-Training

> Nguồn: https://arxiv.org/abs/2612.14277 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14277v1 Announce Type: new 
Abstract: Although post-training on reasoning data has become a standard approach for improving the task-solving ability of large language models, it remains unclear what constitutes the right reasoning data mixture for a given target task. Prior work on data-mixture optimization has largely focused on pretraining, while optimizing reasoning data for post-training remains underexplored. In this work, we propose ReaDMi, a reasoning data mixture optimization approach that performs task-conditioned mixture-optimization over multiple attributes of reasoning data, such as domain and reasoning-trace length. We introduce a factorized parametrization of data mixtures that makes the multi-attribute combinatorial design space tractable. We sample a large set of candidate mixtures, conduct 200+ proxy post-training runs, fit a regressor, and perform regressor-informed search to identify the optimal mixture. Using OpenThoughts-3 as the source dataset, we find that task-aware reasoning-data mixtures improve performance over baselines on average for AIME, MATH-500, LiveCodeBench, and GPQA. We further show that mixtures discovered using proxy training runs with 7B-parameter models transfer to larger models and larger post-training datasets.
