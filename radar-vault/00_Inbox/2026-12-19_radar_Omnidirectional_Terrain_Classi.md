---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27969
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Omnidirectional Terrain Classification for Single-Camera Mobile Robots Using Panoramas From a LiDAR-Conditioned Diffusion Model

> Nguồn: https://arxiv.org/abs/2612.27969 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27969v1 Announce Type: new 
Abstract: Terrain-aware mobile robots need the ground class on all sides, yet many carry only one front camera and a 360$^\circ$ light detection and ranging (LiDAR) sensor, so ground color and texture are observed only ahead. We infer the missing appearance and use it only where the LiDAR sensor measures the ground. A diffusion model conditioned on the current front image and LiDAR scan generates a 360$^\circ$ panorama that keeps the measured front pixels. A frozen segmentation model segments the panorama, and its class probabilities are sampled only at LiDAR ground points and pooled into 1-m cells, so the generated image adds no spatial measurements. A gradient-boosting classifier fuses these features with LiDAR geometry, bird's-eye-view features, and front-view semantics. We evaluated the method on one ShanghaiTech Mapping Robot traversal, in which 64.5% of the labeled ground cells lie outside the front-camera view. Over a matched baseline without generated features, out-of-view F1 against automatic labels on a test subset rose from 57.8 to 67.7 for sidewalk and from 51.4 to 63.6 for road, and macro-F1 rose from 44.2 to 49.6. A population-weighted human-judgment estimate of out-of-view accuracy rose from 67.3% to 76.2%.
