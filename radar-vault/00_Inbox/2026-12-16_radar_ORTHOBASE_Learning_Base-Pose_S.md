---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20144
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# ORTHOBASE: Learning Base-Pose Sequences for Multi-Object Mobile Manipulation from Top-Down Orthographic Scene Projections

> Nguồn: https://arxiv.org/abs/2612.20144 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20144v1 Announce Type: new 
Abstract: Mobile manipulators must decide where to position their base and in which order to grasp objects distributed across one or more workspaces. Existing sequential planners rely on explicit object poses and accurate feasibility estimates, whereas visual base-placement methods address a single manipulation goal. We present ORTHOBASE, a two-stage framework that plans base-pose sequences from top-down orthographic scene projections. ORTHOBASE separates where the robot can manipulate from where it should go next: an equivariant TransporterNet predicts object-conditioned candidate poses and calibrated manipulation-feasibility probabilities, and a graph-based reinforcement learning policy selects stops by reasoning about navigation cost, overlapping object coverage, and observed outcomes. With ground-truth feasibility, ORTHOBASE achieves navigation costs within 1-3% of the candidate-set minimum while using fewer stops. Under prediction and base-placement errors, its standard and robustness-aware variants trade navigation efficiency against failed attempts. In an offline evaluation on 23 real-scene reconstructions, ORTHOBASE completes all scenes versus 20 for expected-cost solvers, with half as many failed attempts and fewer stops, but longer paths. We also demonstrate closed-loop execution on a real robot. Our results show that manipulation-oriented base-pose sequencing can be learned directly from top-down orthographic scene projections.
