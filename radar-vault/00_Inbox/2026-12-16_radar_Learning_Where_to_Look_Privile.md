---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19612
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Learning Where to Look: Privileged Observation-Goal Distillation for Active VLA Manipulation

> Nguồn: https://arxiv.org/abs/2612.19612 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19612v1 Announce Type: new 
Abstract: Existing vision-language-action (VLA) policies primarily rely on passive visual observations, which may lack the evidence required for manipulation when targets are occluded or outside the field of view. We propose Privileged Observation-Goal Distillation (POGD), a framework that equips pretrained VLA policies with active wrist-camera viewpoint adjustment. During training, a teacher uses privileged RGB-D and geometric information to predict observation goals, while a student learns to infer these goals from wrist images, proprioception, and motion history through demonstration supervision and goal-level distillation. The student learns where to look rather than imitating teacher actions: predicted goals guide short-horizon viewpoint adjustments, while a separate manipulation branch learns task execution from demonstrations. By transferring privileged perception into deployable active observation, POGD acquires task-relevant visual evidence in a closed loop before manipulation, without additional cameras or privileged inputs at deployment. Across four RoboTwin scenarios, POGD improves average task success from 24.50% to 42.25% over fine-tuned {\pi}0.5. Controlled experiments show that privileged information improves goal prediction and task performance beyond non-privileged teacher supervision. Real-world experiments further validate the framework in deep-container retrieval and out-of-view grasping.
