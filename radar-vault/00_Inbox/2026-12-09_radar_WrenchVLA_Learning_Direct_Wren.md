---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12116
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# WrenchVLA: Learning Direct Wrench Control from Motion Demonstrations

> Nguồn: https://arxiv.org/abs/2612.12116 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12116v1 Announce Type: new 
Abstract: Many manipulation tasks require precise control of contact forces and torques. Most Vision-Language-Action (VLA) models, however, predict pose trajectories and leave contact forces to the low-level controller rather than directly commanding end-effector wrenches. As a consequence, demonstration data is recorded almost exclusively as pose trajectories, and the wrench-annotated data needed to train policies that directly command contact forces remains scarce. To overcome this gap, we present WrenchVLA, the first multi-task VLA that uses an end-effector wrench as its sole action space, together with a novel scheme to train it using only readily available motion demonstrations, without recorded wrench commands. During training, a differentiable robot model predicts the motion produced by a sequence of wrench commands, accounting for measured or reconstructed interaction wrenches. Our dynamics loss compares the poses and velocities induced by the predicted wrench against the demonstration. In preliminary experiments, we demonstrate that WrenchVLA is capable of accurately reproducing the requested wrench behavior on a pressing task in simulation, succeeds in almost all real-robot gear insertion trials, and still remains competitive in simulation benchmarks that require high positional accuracy despite using direct regression that reduces inference time by up to a factor of four
