---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38246
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# Outlier Rejection for 3D Imaging Sonar via Isotonic Regression

> Nguồn: https://arxiv.org/abs/2612.38246 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38246v1 Announce Type: new 
Abstract: Imaging sonar measurements are prone to outlier contamination caused by multipath and sidelobe effects, making effective outlier rejection critical for reliable perception. Existing rejection methods typically rely on multiview consistency, which demands precise odometry, or cross-modal consistency from an additional 3D sensor. However, neither source is readily available in underwater environments. To address this limitation, this letter presents a single-view outlier-rejection method for 3D imaging sonar observations that leverages consistency from a monocular RGB camera. First, a custom target board visible to both modalities is introduced alongside a circle-center positioning algorithm for robust, automated sonar-camera extrinsic calibration, allowing sonar returns to be transformed into the camera frame. Next, a deep-learning-based monocular depth estimation (MDE) network predicts the order-consistent scene structure. A robust isotonic regression model then maps MDE values to metric sonar depths despite the presence of outliers. The resulting discretized objective is solved to global optimality via dynamic programming. Evaluated through both simulations and real-world pool experiments, the proposed framework demonstrates accurate extrinsic calibration and effective outlier rejection.
