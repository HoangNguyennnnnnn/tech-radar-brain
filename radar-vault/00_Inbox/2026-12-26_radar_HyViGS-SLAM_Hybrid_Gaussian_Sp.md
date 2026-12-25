---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41122
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model

> Nguồn: https://arxiv.org/abs/2612.41122 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.41122v1 Announce Type: new 
Abstract: Gaussian Splatting (GS) enables SLAM systems to construct dense maps with high-quality rendering, but balancing localization accuracy, rendering quality, and computational efficiency remains challenging. Classical sparse SLAM provides efficient localization but limited geometric priors for Gaussian mapping, while learning-based dense visual estimation introduces substantial computational costs. Geometric foundation models (GFMs) offer an alternative by providing dense geometric priors through feed-forward inference. Therefore, we propose HyViGS-SLAM, an efficient hybrid GS-SLAM system that combines classical visual-inertial estimation with GFM in an asynchronous architecture. A classical visual-inertial estimator provides real-time pose estimates, while a GFM predicts dense geometric priors. The Gaussian mapper incrementally constructs and optimizes the map using these geometric priors. To further improve mapping efficiency, we organize Gaussian map expansion and optimization at the batch level and decouple density control from the number of optimization iterations. Experiments on multiple real-world datasets demonstrate that HyViGS-SLAM achieves competitive localization accuracy and high-quality rendering while reducing computational and memory requirements. Across ORI sequences R03-R05, HyViGS-SLAM achieves 2.36 to 3.02 times the reported frame rates of VINGS-Mono and VIGS-SLAM, with 57.9% to 71.8% lower reported peak GPU memory usage. We will release our source code at https://geneta2580.github.io/HyViGS-SLAM.io/.
