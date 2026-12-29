---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43654
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# GOLD: Gravity-Free, Orientation-Invariant LiDAR Place Recognition with Utonia-Distilled Features

> Nguồn: https://arxiv.org/abs/2612.43654 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43654v1 Announce Type: cross 
Abstract: LiDAR place recognition is mostly studied on road vehicles, where the sensor stays level. Handheld and aerial platforms and tilted mounts offer no such guarantee. The strongest methods, however, rely on bird's-eye views, range images, or networks trained on upright scans, and degrade already at a moderate tilt. We propose to learn the orientation invariance in the point features themselves, by distilling a 3D foundation model into a compact student whose input we rotate at random. The features of the foundation model transfer across sensors and scenes, but change with the orientation of the scan. The student learns to reproduce those of the upright scan from any orientation. The descriptors and the geometric verifier that we build on the student thus need no inertial unit and no ground plane. The verifier returns the six-degree-of-freedom relative pose. We train on a few KITTI sequences and evaluate zero-shot on single raw scans from handheld, aerial, and vehicle datasets. Within a session, our method, GOLD, is ahead of the strongest methods that assume a level sensor, on handheld and aerial platforms and on sensors with few beams. Its recall stays flat when we rotate the scans onto their side, where the released models that we tested collapse. GOLD runs online on a desktop GPU. We release code and weights.
