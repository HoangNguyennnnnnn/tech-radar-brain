---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2512.09537
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# REASAN: Learning Reactive Safe Navigation for Legged Robots

> Nguồn: https://arxiv.org/abs/2512.09537 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2512.09537v2 Announce Type: replace 
Abstract: We present a novel modular learning framework for legged reactive navigation in complex dynamic environments using LiDAR sensing. The system comprises four simulation-trained modules: three reinforcement-learning (RL) policies for locomotion, safety shielding, and navigation, and a Transformer-based exteroceptive estimator that processes raw LiDAR point clouds into a ray-based egocentric scene representation. This modular decomposition of complex legged motor-control tasks enables lightweight neural networks with simple architectures, trained using standard RL practices with targeted reward shaping and curriculum design, without reliance on heuristics or sophisticated policy-switching mechanisms. We conduct comprehensive ablations to validate our design and characterize the balance between collision avoidance and task completion in challenging reactive navigation scenarios. The resulting reactive safe navigation (REASAN) system achieves fully onboard, real-time reactive navigation across both single- and multi-robot settings in complex environments using a single LiDAR sensor. We release our training and deployment code at https://github.com/ASIG-X/REASAN.
