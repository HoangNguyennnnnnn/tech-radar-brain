---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12589
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# RoboRAS: A Unified Calibration and Domain Randomization System for Zero-Shot Sim-to-Real

> Nguồn: https://arxiv.org/abs/2612.12589 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12589v1 Announce Type: new 
Abstract: Collecting real-world interaction data is expensive, limiting the scalability of robotic manipulation policies; synthesizing data at scale in simulation for zero-shot real-world transfer is a key path to overcoming this bottleneck. However, real robots and simulators suffer from simultaneous kinematic, sensing, and control mismatches, and existing work lacks an end-to-end Real-to-Sim-to-Real (R2S2R) pipeline connecting calibration with domain randomization (DR). To address this gap, we present RoboRAS (Robot Reality-Alignment System), a unified cross-embodiment R2S2R calibration and posterior-driven DR system requiring no external metrology -- relying solely on onboard sensors and low-cost calibration boards. In calibration, RoboRAS performs robust MAP estimation on a product manifold with second-moment covariance calibration to eliminate posterior collapse. In transfer, we introduce Sim-Admissible Equivalent Projection (SAEP) to optimally map the high-dimensional calibrated posterior onto simulator-tunable parameters, yielding a tuning-free joint DR distribution and theoretical bounds linking calibration error to real-world transfer success. Across dual-arm, wheeled-arm, and humanoid platforms, RoboRAS cuts reprojection error by up to 84% over open-source tools, reduces closed-loop 3D tracking error by nearly an order of magnitude, and restores 90% confidence coverage from < 2% to 93.3% overall. The resulting DR achieves 88% zero-shot manipulation success, outperforming hand-tuned DR and other baselines.
