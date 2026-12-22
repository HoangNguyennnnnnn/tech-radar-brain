---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29980
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# InterHarness: Agentic Synthesis of Diverse Dexterous Humanoid Loco-Manipulation

> Nguồn: https://arxiv.org/abs/2612.29980 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29980v1 Announce Type: new 
Abstract: General-purpose humanoid loco-manipulation in human environments demands large-scale, diverse whole-body interaction data with dexterous hand-object contact. Teleoperation demands skilled operators, while motion capture or video retargeted to a robot imposes human contacts on a different body, leaving hands inside objects and feet sliding. We present InterHarness, a simulation harness where a coding agent synthesizes embodiment-native data without task demonstrations by writing programs over a growing skill library. Each skill pairs code-planned kinematic references with physics-validated grasps on the robot's own hand, a sparse whole-body tracker, and executable checks. A vision-language critic reviews rendered rollouts, and the agent turns each critique into a new check, so passing programs scale unattended. Our key insight is that composition lowers the cost of diversity: as the library grows, new complex tasks reuse existing skills and accumulated checks, requiring less new code and critique. In one week, the coding agent wrote more than 60 task programs for the G1 and H2 humanoids and SMPL-X, from pick-and-place to mopping three rooms in one 190 s rollout, and produced over 70 h of checked data on the G1 alone. Evaluated on the G1 and H2 against UMR-retargeted GRAB and OMOMO, InterHarness reduces hand-object penetration from 30-47% to under 1% of frames and object floating from 10-35% to at most 1% of transport frames, while achieving higher motion diversity. We hope InterHarness lowers the barrier to synthesizing functional dexterous loco-manipulation data, turning a specialized, labor-intensive process into a routine task anyone can accomplish effortlessly.
