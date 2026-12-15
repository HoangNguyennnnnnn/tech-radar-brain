---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18229
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# RPGNav: Reference-Route Progress Guidance for Online Topological Vision-Language Navigation

> Nguồn: https://arxiv.org/abs/2612.18229 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18229v1 Announce Type: new 
Abstract: Online topological Vision-Language Navigation (VLN) enables long-horizon planning through structured spatial memory, yet its training largely relies on step-wise expert-action supervision. While effective for learning navigation decisions, such supervision underutilizes the rich sequential structure embedded in reference trajectories, which provides valuable cues about the relative stages of different locations along a route. To better exploit this information, we propose RPGNav, a reference-route progress-guided framework that enriches online topological planning with node-level route-stage supervision. Specifically, RP-DAgger transfers reference-route ordering into auxiliary labels for nodes discovered during online exploration, complementing conventional expert-action imitation. Building upon this supervision, RP-Planner learns instruction-conditioned representations shared by auxiliary route-stage prediction and gated residual action scoring, enabling the planner to internalize route-ordering cues for more informed waypoint selection without requiring reference trajectories at inference. Extensive experiments on R2R-CE and RxR-CE demonstrate consistent gains in both navigation success and reference-route fidelity, showing that route-stage supervision promotes faithful route following beyond mere goal reaching. Furthermore, real-world deployment on a Unitree G1 humanoid robot validates RPGNav's effectiveness in sequential landmark navigation where the baseline fails.
