---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20047
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# MonoS6VO: Efficient Mamba-Based Monocular Visual Odometry for Forest Environments

> Nguồn: https://arxiv.org/abs/2612.20047 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20047v1 Announce Type: new 
Abstract: UAVs flying under forest canopy cannot rely on GNSS and must estimate their motion from onboard sensors. Cameras suit small platforms in weight, power, and cost, but forests challenge visual odometry (VO) with repetitive textures and abrupt illumination changes. State of the Art learned feature matchers handle such ambiguity well, yet their attention layers scale quadratically with the number of keypoints, and most learned monocular VO methods recover translation only up to scale, requiring additional sensors or external alignment. We propose MonoS6VO, a monocular VO pipeline built on two components. SelectiveGlue, our main contribution, replaces intra-image self-attention entirely with a state-space model based on Mamba-3 concepts, making intra-image context aggregation linear in the number of keypoints while retaining cross-attention between images. The Fourier Pose Decoder treats correspondences as an unordered set, down-weights outliers through attention pooling, and decouples translation into direction and magnitude to regress metric motion directly. On TartanAir forest scenes, MonoS6VO reduces absolute trajectory error from 11.86 m to 7.32 m on average relative to ForestVO, with higher matching accuracy, and runs at 1.38x the frame rate with 36% less memory. We also present a dataset of real-world UAV forest flights. Evaluation shows MonoS6VO as a promising approach for forest environments, consistently outperforming the state of the art across all metrics and achieving lower trajectory errors than a commercial VO solution.
