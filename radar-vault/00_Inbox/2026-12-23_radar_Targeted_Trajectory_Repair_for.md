---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32777
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Targeted Trajectory Repair for Failure-Aware Demonstration Augmentation

> Nguồn: https://arxiv.org/abs/2612.32777 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32777v1 Announce Type: new 
Abstract: Demonstration augmentation supports learning robot manipulation policies from a small set of successful demonstrations. These methods transfer complete trajectories to new object poses or scene configurations, improving spatial generalization while reducing data collection cost. However, existing augmentation methods generate additional data independently of the policy's learning progress, leading much of the added data to repeat behaviors the policy has already learned while adding little data to the task phases it performs poorly. We propose Targeted Trajectory Repair (TTR), a failure-aware demonstration augmentation framework that uses policy failures exposed in simulation to guide targeted repair generation. TTR rolls out an initial policy in task-matched physics simulation, uses a learnable Score Policy to localize where failed executions begin to deviate, and selects recoverable states preceding these failures. A motion planner then generates task-completing repair suffixes from the selected states. Only successful repairs are retained and combined with the original and augmented demonstrations for weighted retraining before deployment on the real robot. Experiments on 18 manipulation tasks across ManiSkill3, robosuite, and a real Franka Research 3 platform show that TTR improves task success under matched numbers of demonstrations and training strategies, with larger gains on tasks involving localized contact and alignment errors.
