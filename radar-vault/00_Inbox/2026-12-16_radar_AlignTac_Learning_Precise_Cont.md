---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20198
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# AlignTac: Learning Precise Contact Geometry and Pose from Sparse Labels

> Nguồn: https://arxiv.org/abs/2612.20198 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20198v1 Announce Type: new 
Abstract: Vision-based tactile sensors can tell a robot exactly how it touches an object, resolving contact depth, surface normals and object pose at sub-millimeter scale, but learning this perception requires equally precise labels. Standard real-world sensor calibration pipelines derive labels from known object meshes via calibrated robot kinematics, yet calibration is costly and easily invalidated by kinematic errors or hardware changes. AlignTac turns a few calibrated touches into supervision for unlabeled contacts across sessions and held-out objects. We pair each calibrated tactile image with many perturbed poses of its object mesh and train an aligner to recover the known contact state. The aligned mesh supplies depth, normal, and planar pose labels without further kinematic calibration. Small registration errors harm contact reconstruction more than pose estimation. We therefore supervise pose with every aligned touch and supervise depth and normals only when rendered and observed tactile images agree closely. After remounting, AlignTac achieves higher contact overlap and lower rotation error with 25 calibrated touches per object (8% of the original labels) than a predictor trained on the full set. Adding unlabeled remount images raises direct pose success within $2^\circ$ from 24.5% to 39.5%. Reusing the aligner at test time raises success to 91.6%. Our code will be released upon acceptance.
