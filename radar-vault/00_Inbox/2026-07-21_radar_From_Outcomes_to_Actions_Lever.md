---
type: rss-capture
created: 2026-07-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.16257
published: "Tue, 21 Jul 2026 00:00:00 -0400"
---

# From Outcomes to Actions: Leveraging Hindsight for Long-Horizon Language Agent Training

> Nguồn: https://arxiv.org/abs/2607.16257 · 📅 Tue, 21 Jul 2026 00:00:00 -0400

arXiv:2607.16257v1 Announce Type: new 
Abstract: Reinforcement learning (RL) has become a widely adopted technique for improving large language models (LLMs) on complex tasks. Despite this progress, existing RL methods still face challenges in training agents with longer-horizon interactions. One major bottleneck is distinguishing the contribution of different actions in long-horizon interaction, leading to high optimization variance. To address this, we introduce a novel policy gradient method, Hindsight Policy Optimization (HPO), that projects both the current policy distribution and the hindsight distribution into an intent space and extracts low-variance learning signals from the Wasserstein distance between them. We theoretically and empirically show that aggregating semantically similar states and actions in the intent space yields a bounded-variance estimator and improves policy performance stably. Our code is available online.
