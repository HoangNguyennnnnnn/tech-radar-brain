---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14329
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Improving Obstacle Avoidance in NoMaD: Training-Free and Expert-Guided Fine-Tuning

> Nguồn: https://arxiv.org/abs/2612.14329 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14329v1 Announce Type: new 
Abstract: We investigate obstacle avoidance in NoMaD, a goal-conditioned visual navigation policy, through closed-loop driving experiments in CARLA. While NoMaD reliably reaches goals in obstacle-free environments, its performance degrades when obstacles are introduced. Our analysis shows that in most failures none of the sampled trajectory candidates avoids the obstacle, whereas a suitable conditioning context enables the frozen diffusion policy to do so. Building on this finding, we explore two methods: (1) a training-free method that up-weights the goal-fusion contextualized token at inference time, and (2) an expert-guided approach that fine-tunes the visual encoders and Transformer on demonstrations collected by a hybrid expert combining NoMaD, Hybrid A*, and MPPI, while keeping the diffusion policy frozen. Across 60 closed-loop trials per method in Town04 and Town05, the training-free method raises the obstacle-avoidance success rate from 15.0% (original NoMaD) to 40.0%, while encoder fine-tuning further reaches 58.3%.
