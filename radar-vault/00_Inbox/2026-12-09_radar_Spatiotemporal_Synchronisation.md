---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12579
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Spatiotemporal Synchronisation of an Onboard Multisensor System for Railway Perception and Mapping

> Nguồn: https://arxiv.org/abs/2612.12579 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12579v1 Announce Type: new 
Abstract: This paper presents a locomotive-mounted multisensor system for railway perception and mapping. The system associates camera, LiDAR, inertial and navigation measurements by timestamp and registers them in the Livox Avia LiDAR frame. The acquisition computer synchronises the camera and LiDAR clocks to a global navigation satellite system time reference using the Precision Time Protocol. Timestamps from the independently timed navigation unit are converted to Coordinated Universal Time for data association. A robot arm positions a checkerboard for camera intrinsic calibration, and scan matching aligns the two LiDARs. The nominal rail gauge constrains the initial LiDAR-camera transformation. LightCalibNet, a network with 1.65 million parameters, refines this transformation using multiscale cross-modal matching and confidence-weighted geometric optimisation. On KITTI and OSDaR23, we evaluated the network with initial perturbations of up to 0.5 m per translation component and 5 degrees per rotation-vector component. The mean absolute translation errors, averaged over the three axes, were 0.57 and 1.72 cm, respectively. The corresponding mean absolute errors across the three relative Euler angles were 0.04 degrees and 0.09 degrees. Field trials on a heavy-haul locomotive covered approximately 15 km. Across three 60s intervals, the 95th-percentile absolute timestamp differences were below 2.4 ms for camera and LiDAR observations paired with the Avia inertial measurements and ranged from 43.3 to 47.8 ms for camera-LiDAR pairs. The aligned measurements were used to reconstruct a dense coloured point-cloud map of the railway corridor.
