---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31747
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Foveated Radar-Camera Fusion for Long-Range Object Detection

> Nguồn: https://arxiv.org/abs/2612.31747 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31747v1 Announce Type: new 
Abstract: Detecting distant objects is essential for autonomous highway driving, yet perception degrades with range as objects shrink in the image and radar returns become sparse. Image foveation can be used to magnify distant regions and preserve small details, while radar supplies complementary geometric and motion cues; however, combining these two techniques requires associating sparse radar returns with non-uniformly warped image features. We propose Foveated Radar-Camera Fusion (FoRC), a framework for long- and ultra-long-range 2D object detection operating in perspective image space. FoRC first applies saliency-based warping to magnify distant objects. It then enriches radar returns with multi-scale visual context and renders them into a dense radar feature pyramid via feedforward Gaussian splatting. The Gaussian covariances are adapted using the local Jacobian of the foveation warp, keeping them aligned with the foveated image space, and deformable cross attention then allows image features to collect relevant radar evidence around the projected neighborhood. On the TruckDrive dataset, FoRC achieves 52.68% overall mAP and 28.38% ultra-long-range mAP, outperforming existing baselines by 7.27 and 6.01 points, respectively.
