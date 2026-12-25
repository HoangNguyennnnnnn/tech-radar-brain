---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41434
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies

> Nguồn: https://arxiv.org/abs/2612.41434 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.41434v1 Announce Type: new 
Abstract: Recent work shows that agents based on large language models can act as robot policies that plan movements and adapt them through visual feedback. These results use robots with parallel grippers, and it remains unclear whether the approach extends to dexterous manipulation, where an agent must coordinate multiple joints across the arms, hands and torso. We present ProDigi, an agentic policy for bimanual dexterous manipulation. In a one-time preparation phase, before it sees any task, ProDigi uses a robot model, camera calibration and basic motion-checking tools to write and test its own code for perception, motion planning and grasping. During a task, it plans each second of motion for all 57 joints of the Proception 1 robot from camera images and joint measurements, and then observes the result. To study such agents under controlled conditions, we introduce RoboLab-Dex, which places a simulated Proception 1 in the 120 tasks of the RoboLab-120 benchmark. ProDigi solves 110 of these tasks (91.7%), and 113 (94.2%) with scoring corrections, compared with 89.2% for the best published result on RoboLab-120, which uses the original single-arm robot with a parallel-jaw gripper. Ablation studies show that preparation and a movable waist contribute most to this result, and that a newer model helps more than additional reasoning. On the physical robot, ProDigi succeeds zero-shot in 12 of 15 trials across five tasks, including sorting waste and stacking bowls.
