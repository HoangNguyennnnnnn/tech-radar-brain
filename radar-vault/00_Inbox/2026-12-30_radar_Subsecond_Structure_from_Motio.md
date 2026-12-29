---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45186
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Subsecond Structure from Motion: From Photos to Trained Gaussians in About One Second

> Nguồn: https://arxiv.org/abs/2612.45186 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.45186v1 Announce Type: new 
Abstract: Training a 3D Gaussian Splatting model now takes less than a second, but computing the camera poses it needs still takes minutes. We present a structure-from-motion system in which almost all computation, from decoding the photos to bundle adjustment, runs in large batches on one GPU. It uses classical components and no learned ones: SIFT, pair selection by votes of coarse features, the 5-point algorithm, rotation averaging, convex position estimation and dense Schur-complement bundle adjustment. On the nine scenes of Mip-NeRF~360, it computes the poses from the photo files in 0.42 s on average on an RTX~4090. Combined with InstantGS, it turns photo files into a trained model in 0.95 s on average over 13 standard scenes, or in 1.81 s with a setting that gives higher quality. This is much faster than existing methods. Code: https://github.com/harryzhangzhx/FlashSfM
