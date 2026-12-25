---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38079
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# Terrain-Aware Whole-Body MPC for Agile Quadrupedal Locomotion

> Nguồn: https://arxiv.org/abs/2612.38079 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38079v1 Announce Type: new 
Abstract: We present a terrain-aware whole-body model predictive controller (MPC) for agile quadrupedal locomotion that jointly optimizes whole-body motion, contact forces, and continuous foothold placement under explicit physical bounds. To run full rigid-body dynamics in real time, we introduce a reduced inverse-dynamics formulation that eliminates unactuated base accelerations while preserving exact base-joint inertial coupling and imposing explicit nonlinear bounds on recovered actuator torques. From an online local elevation map, we extract soft foothold references, fitted contact planes, oriented friction cones, and edge-aware touchdown regions, coupling the optimizer to hardware via contact-aided estimation, delay prediction, measured contact feedback, and asynchronous inverse-dynamics tracking. On 448 frozen test problems under a 12 ms solve budget, our sequential quadratic programming (SQP) solver reaches deployment-grade physical tolerances on 100% of stance, trot, and takeoff problems and 81-89% of flight and landing problems, matching acados in acceptance while reaching acceptable iterates 1.4-2.2x faster and outperforming ProxDDP. In simulation, we show that our sensed-map controller matches an exact map across stairs, rough ground, and ramps where blind planning fails as difficulty increases, completing 108/120 obstacle-course runs, 30/30 in-place jumps, 27/30 flat forward jumps, and 63/90 platform jumps up to 20 cm. On a physical Unitree Go2, we achieve 100/100 successive in-place jumps across ten runs with every solve under 12 ms, and 22/30 operator-driven crossings of a 15 cm pallet on the online sensed map with fewer than 1% of solves over budget. We further verify fully onboard execution at 48 Hz in a sample trotting run and demonstrate push recovery, jumping, and uneven-terrain traversal on hardware with the same unified controller. Video: https://youtu.be/U8LSuHdxcJ8
