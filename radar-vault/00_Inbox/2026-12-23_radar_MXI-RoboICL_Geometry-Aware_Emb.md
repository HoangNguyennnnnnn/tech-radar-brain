---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31854
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# MXI-RoboICL: Geometry-Aware Embodied In-Context Learning

> Nguồn: https://arxiv.org/abs/2612.31854 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31854v1 Announce Type: new 
Abstract: Learning manipulation from a single visual demonstration requires relating the demonstrated actions to the robot and camera configuration in a new scene. Changes in viewpoint and gripper pose make this correspondence difficult to infer from RGB images alone. We present MXI-RoboICL, an embodied in-context learning framework with a frozen vision-language model. Within a 24-transition budget, it allocates 18 slots to sampled demonstration transitions and up to six slots to interactions from the current episode. The policy pairs each wrist image with its capture-time camera pose and robot state, and overlays the grasp center and inner finger-pad edges on wrist views. It also receives the 3D grasp center, the projected pixel coordinates, and the pad separation. Across 34 core RoboDojo tasks, the core static specification has a median length of 7,018 characters, 64.7--84.5% shorter than the four baseline medians. With GPT-6 Astra, MXI-RoboICL scores 75.93 on these 34 one-shot tasks (597 scored layouts), the highest four-category mean among the eight systems compared. Including eight zero-shot Open tasks, the five-category mean is 75.37 across 42 tasks.
