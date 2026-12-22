---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31701
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Calibration-Preserving Source-Free Detector Adaptation for Detection and Tracking in Low-SNR Video

> Nguồn: https://arxiv.org/abs/2612.31701 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31701v1 Announce Type: new 
Abstract: In imagery and video with low signal-to-noise ratios (SNR), including cell microscopy, sonar surveys, and wildlife video, self-training approaches for domain adaptation result in higher detector performance at the cost of detector miscalibration. We show how existing self-training methods boost detections' confidence scores, which boosts detector performance, but makes source-defined tracking thresholds ineffective. We demonstrate this phenomenon across three datasets and two detectors. We propose a modified self-training approach that uses temporal persistence to keep the confidence distribution closer to that of the source model. We also add a weak count label to existing unsupervised source-free adaptation methods, and show when this additional weak signal improves detection and tracking performance. Our framework allows for fair comparison across adaptation methods, and our method increases both mAP$_{50}$ and HOTA target performance on low-SNR datasets. Project webpage is at https://suzanne-stathatos.github.io/TrajectoryOD/. Code is at https://github.com/suzanne-stathatos/TrajectoryOD.
