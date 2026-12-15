---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17805
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# CLAMPS: Trans-Dimensional Uncertainty Calibration for Contact-Rich Tasks

> Nguồn: https://arxiv.org/abs/2612.17805 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17805v1 Announce Type: new 
Abstract: Planning reliably for contact-rich tasks benefits from calibrated state uncertainty estimates across both free space and lower-dimensional contact surfaces. However, state uncertainty changes abruptly at contact in both shape and dimension, making it challenging to model. While learning-based approaches can perform some contact tasks without explicit dynamics models, they lack formal coverage guarantees. Conformal prediction (CP) enables provable finite-sample calibration without imposing distributional assumptions. Yet existing CP methods do not maintain coverage across both free space and contact, include unsupported contact modes in their prediction regions, or become overconservative, preventing their use for planning under tight tolerances. We present CLAMPS (Conformal Local Anisotropic Manifold-aware Prediction Sets), a method that transforms uncalibrated particle-based uncertainty estimates into tight, calibrated trans-dimensional prediction regions. CLAMPS prevents calibration from adding unsupported contact modes via a manifold-aware nonconformity score, adapts its prediction regions to the local uncertainty shape via per-particle ellipsoids, and prevents constructing extremely overconservative regions through a novel symmetric Mondrian group merging strategy. Across simulated tilting marble maze and zero-chamfer peg-insertion tasks, CLAMPS achieves the user-specified coverage in both free space and contact, shrinks prediction regions up to 6.25x over calibrated baselines, and reaches 97% and 98% closed-loop planning success (vs. 68% and 80% for the best baselines).
