---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26008
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# LARO: Look-Ahead and Roll-Out with a Dual-Mode World-Action Model for Visual Navigation

> Nguồn: https://arxiv.org/abs/2612.26008 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26008v1 Announce Type: new 
Abstract: Image-goal visual navigation requires balancing fast reactive control with forward planning: end-to-end policies lack action verification, whereas generative world models incur high diffusion latency. We propose LARO (Look-Ahead and Roll-Out), a dual-mode world-action model that uses one latent world model to guide trajectory generation and evaluate candidates in real time. Look-Ahead predicts goal-conditioned future states and decodes a draft via inverse dynamics to guide diffusion sampling and fusion. Roll-Out masks the goal to predict all candidates' visual outcomes in one pass, then ranks them by similarity to the goal image. To avoid costly pixel reconstruction, we learn a compact latent space for navigation in two stages. Stage I combines spatiotemporal fusion, navigation supervision, and VGGT distillation to encode ego-motion and 3D geometry. Stage II freezes an encoder copy to provide stable future latent targets. LARO reaches 1.13/0.33 macro ATE/RPE across four real-world navigation datasets, 41.5% simulation and 86.7% zero-shot quadruped success rates with substantially fewer collisions, and 10 Hz onboard deployment.
