---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14562
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# ESIMoF: Embodied Safety-Informed Motion Filtering for Robot Manipulators

> Nguồn: https://arxiv.org/abs/2612.14562 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14562v1 Announce Type: new 
Abstract: Candidate trajectories for redundant multi-robot manipulators may satisfy their intended Cartesian tasks while violating kinematic or collision constraints. We present ESIMoF, an offline full-body motion-filtering framework that locally modifies such trajectories before execution. Given a candidate pose and twist sequence, ESIMoF performs a forward numerical rollout in which the Cartesian twist and redundant nullspace motion of each manipulator are jointly optimized. Closest-point signed-distance queries yield locally linearized barrier constraints for robot-environment, self-collision, and inter-robot body pairs, while locally linearized workspace and orientation constraints, sampled Cartesian-motion limits, and joint limits are incorporated in the same per-sample optimization. Each fixed-data per-sample problem is convex, and completed rollouts undergo samplewise post-validation. Dual-FR3 evaluations show negligible changes to feasible trajectories, correction of modeled geometric and motion-limit violations at sampled states, and hardware execution of selected outputs.
