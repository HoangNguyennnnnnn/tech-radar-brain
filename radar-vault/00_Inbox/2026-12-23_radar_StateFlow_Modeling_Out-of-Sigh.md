---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31529
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# StateFlow: Modeling Out-of-Sight State Evolution of Video World Model

> Nguồn: https://arxiv.org/abs/2612.31529 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31529v1 Announce Type: new 
Abstract: Current world models can predict future videos conditioned on control signals and historical observations, but mostly focus on static scenes and fail to model how the world evolves out of sight. We study Out-of-Sight State Evolution, predicting how previously observed states have progressed when they return to view, requiring plausible state evolution and consistent static attributes. To address this, we propose StateFlow. First, Space-Time Aware Memory organizes historical frames in a spatio-temporal space indexed by camera pose and time. When generating each chunk, we select frames to maximize spatio-temporal coverage, providing spatial context and temporal evidence for consistent, plausible state prediction. Second, we introduce a two-stage training curriculum: video-splicing pretraining inserts unrelated clips into videos to simulate camera look-away during event progression, improving generalization across diverse types of state evolution; fine-tuning on a customized dataset then enables smooth world changes along camera-revisit trajectories. Experiments on our benchmark and public benchmarks show that our method outperforms existing baselines.
