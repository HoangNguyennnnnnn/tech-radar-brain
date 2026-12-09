---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2507.06111
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Safety-Gated Sim-to-Real: Pre-Deployment Verification of Policies

> Nguồn: https://arxiv.org/abs/2507.06111 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2507.06111v2 Announce Type: replace 
Abstract: Deploying a simulation-trained controller on hardware hinges on a question that Domain Randomization (DR) cannot answer: is this policy ready to run on this robot, right now? We introduce Safety-Gated Sim-to-Real (SG-SR), an active pre-deployment framework built on top of DR that answers this question without executing the policy under evaluation on hardware. SG-SR couples a repulsive training objective, which amplifies critic-ensemble disagreement on dynamics the policy has not mastered, with a calibrated statistical test evaluated on sparse, suboptimal, reward-free target data such as slow teleoperation. Because the resulting variance is calibrated against nominal data, SG-SR detects and corrects mis-specified randomization ranges entirely in simulation, before any policy rollout on the robot. On the Ant MuJoCo benchmarks, SG-SR separates in- from out-of-distribution dynamics ahead of a conformal detector and four uncertainty-aware offline-RL baselines. On an ANYmal-D quadruped, a gate calibrated on ten teleoperated rollouts flags a mis-specified payload range in simulation, and the corrected policy transfers zero-shot across concrete, carpet, and epoxy. A held-out-axis study shows the gate also flags dynamics shifts on parameters that were never varied during training.
