---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12243
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# MotionAlign: Motion-Guided Spatial Alignment for Human--Robot Calibration

> Nguồn: https://arxiv.org/abs/2612.12243 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12243v1 Announce Type: new 
Abstract: Accurate spatial alignment between heterogeneous agents is essential for human--robot collaboration but remains challenging due to asymmetric sensing perspectives, geometric degeneracy, association ambiguity, and independently accumulated localization drift. To address these problems, this paper proposes MotionAlign, a motion-guided spatial alignment framework for automatic human--robot calibration using onboard RGB-D observations and odometry from both headsets and robots, without fiducial markers or prior alignment. Without any robot detector or appearance model, MotionAlign identifies the robot among anonymous moving objects by matching their observed motion to its communicated odometry, jointly estimating this association and the inter-frame transformation. An analytical observability characterization establishes the relationship between trajectory dispersion, yaw uncertainty, and rotational ambiguity, enabling fusion of odometry- and geometry-based constraints. A multi-hypothesis estimator integrates motion, geometric, and visibility evidence to resolve competing alignments and realize confidence-aware commitment and recovery. On a real walk, MotionAlign achieves median and 90th-percentile overlay errors of 0.10 m and 0.20 m, respectively, reducing the median by 75% and the 90th percentile by 89% relative to a one-time AprilTag alignment followed by odometry. In replay-based tests involving synthetic competing movers, MotionAlign eliminates incorrect initial commitments when the robot remains visible and recovers from incorrect commitments under intermittent visibility.
