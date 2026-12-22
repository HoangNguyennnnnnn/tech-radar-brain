---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32090
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# DANCER: Learning Agile Visual Flight through Clutter

> Nguồn: https://arxiv.org/abs/2612.32090 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32090v1 Announce Type: new 
Abstract: Maintaining dynamically feasible high-speed flight with reliable obstacle avoidance remains challenging for vision-based quadrotor navigation under limited onboard sensing. We present DANCER, a single-stage differentiable reinforcement learning framework for agile flight in clutter. A multimodal context estimator jointly estimates velocity and infers latent context from state and depth-image histories, helping the actor mitigate local trapping under partial observability. To improve dynamic feasibility, a flatness-based regularizer incorporates thrust and body rate limits into point-mass policy training and applies adaptive soft penalties to their violations. A field-of-view-inspired look-ahead loss encourages earlier lateral maneuvers, enabling more efficient high-speed avoidance. Ablation studies demonstrate the contributions of temporal context, feasibility regularization, and the avoidance loss. In simulation, DANCER achieves competitive success rates and flight speeds compared with four state-of-the-art methods in challenging, unseen cluttered environments. Real-world experiments demonstrate zero-shot sim-to-real transfer and agile navigation through clutter, with recovery from local trapping and peak speeds up to 9.4 m/s. A video of the experiments is available at https://youtu.be/JRxS7zc3HPY.
