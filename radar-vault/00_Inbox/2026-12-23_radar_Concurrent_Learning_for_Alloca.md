---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32302
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Concurrent Learning for Allocation Map Identification in Geometric Adaptive Control of Multirotors

> Nguồn: https://arxiv.org/abs/2612.32302 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32302v1 Announce Type: new 
Abstract: We propose an integral concurrent-learning geometric adaptive law that identifies the unknown allocation map of a fully-actuated multirotor on its natural manifold while the robot tracks a desired SE(3) pose. The law combines tracking and momentum errors with a damped Riemannian Gauss-Newton step computed from records of angular velocity, linear acceleration, and measured rotor speeds. The adaptive law estimates each rotor's thrust direction, effective moment arm, thrust coefficient, and reaction-drag coefficient while respecting their underlying manifolds and the map surjectivity. For constant rotor parameters, we prove local uniform exponential stability of a tube for the tracking and the reference-wrench residual errors during data acquisition. Once this acquired data becomes informative, local uniform exponential convergence of the tracking and allocation map errors to zero, without persistent excitation, results. We evaluate the law in closed-loop simulations with sensor noise and large initial parameter errors ranging from 53% to 95%. After only 5 s of adaptation, the maximum relative error across all rotor parameters has decreased by 93.5% for the omnidirectional Octarotor and by 99.0% for the fully actuated Hexarotor while the tracking errors fall below 1 cm and 1 degree within 0.851 s for the Octarotor and 1.016 s for the Hexarotor from the adaptation start.
