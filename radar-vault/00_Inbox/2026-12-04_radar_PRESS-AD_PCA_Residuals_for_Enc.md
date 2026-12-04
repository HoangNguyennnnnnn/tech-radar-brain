---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03160
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# PRESS-AD: PCA Residuals for Encoder Supervision and Scoring in Few-Shot Industrial Anomaly Detection

> Nguồn: https://arxiv.org/abs/2612.03160 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03160v1 Announce Type: new 
Abstract: Anomaly supervised few shot industrial anomaly detection aims to detect and localize defects from scarce normal images and pixel-annotated anomalies. With limited supervision, neural detection heads risk overfitting to observed defects, whereas frozen-feature statistical detectors cannot adapt their representations to defect annotations. We propose PCA Residuals for Encoder Supervision and Scoring (PRESS-AD), which uses a principal component analysis (PCA) residual score fitted to normal features as a shared criterion for supervised feature adaptation and anomaly detection, without a separate learned detection head. Regularized residual whitening provides variance-aware scores and feature gradients for mask-supervised low-rank adaptation with fixed PCA statistics, while normal-only PCA refitting updates the reference as features evolve. Extensive experiments on MVTec-AD and VisA demonstrate that PRESS-AD achieves state-of-the-art detection and localization under matched few-shot supervision budgets, attaining image-level/pixel-level AUROCs of 99.18\%/99.33\% and 98.53\%/99.75\%, respectively.
