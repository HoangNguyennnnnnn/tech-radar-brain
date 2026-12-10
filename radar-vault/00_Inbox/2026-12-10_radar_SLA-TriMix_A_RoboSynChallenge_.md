---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14281
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# SLA-TriMix: A RoboSynChallenge Technical Report

> Nguồn: https://arxiv.org/abs/2612.14281 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14281v1 Announce Type: new 
Abstract: Synthetic demonstrations offer a scalable complement to scarce real-robot data, but limited spatial coverage and discrepancies between simulated and real execution can constrain their effectiveness. We present SLA-TriMix, a data generation and policy training pipeline for bimanual manipulation in RoboSynChallenge. Using 565 curated real-robot demonstrations as references, we align simulator control, camera configurations, and expert behaviors with real execution to cross the sim2real gap. We combine feasibility-constrained, coverage-balanced sampling with domain randomization to generate 9,000 synthetic trajectories across ten tasks, with 900 trajectories per task. Building on SLA, a $\pi_{0.5}$-based policy with OmniVGGT spatial feature distillation, we introduce TriMix, a three-stage training schedule comprising synthetic multi-task training, real-data multi-task adaptation, and task-specific real-data fine-tuning. In the official RoboSynChallenge real-world finals, SLA-TriMix ranked third worldwide with a success rate of 53% (106 out of 200 trials).
