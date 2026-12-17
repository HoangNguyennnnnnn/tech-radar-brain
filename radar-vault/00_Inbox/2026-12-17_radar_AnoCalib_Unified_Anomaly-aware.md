---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23687
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# AnoCalib: Unified Anomaly-aware Feature Calibration for Zero-shot Industrial Anomaly Detection

> Nguồn: https://arxiv.org/abs/2612.23687 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23687v1 Announce Type: new 
Abstract: Zero-shot industrial anomaly detection (ZSAD) aims to localize industrial defects without requiring training data from target domains. Its performance hinges on powerful vision foundation models (VFMs), coupled with scoring mechanisms that measure either cross-image region discrepancy (e.g., MuSc) or image-text similarity (e.g., WinCLIP). These scoring strategies ultimately depend on the extent to which VFM features can discriminate anomalies from normal ones. However, VFMs are primarily optimized for semantic recognition of common object categories, and they lack the inherent capability to perceive and represent the wide variety of visual anomalies existing in industrial scenarios. To address this issue, we propose Anomaly-aware Feature Calibration, short for AnoCalib, a plug-and-play and test-time learnable method for boosting ZSAD via enhanced normal-abnormal discrimination. It integrates three key parts: (i) a test-time trainable adapter that injects anomaly awareness into VFMs; (ii) a calibration loss with three objectives, namely, aligning features with prompts, distinguishing different anomalies, and enhancing hard-sample discriminability; (iii) a label-free cold-start strategy that automatically selects pseudo-normal images and synthesizes pseudo-anomalies for test-time training. Extensive experiments show AnoCalib consistently improves multiple ZSAD frameworks, raising F1 and AUPRO by 22.9% and 11.0% for AnomalyCLIP, and by 4.4% and 1.4% for MuSc. Code will be released on Github. Code is available at https://github.com/HUST-SLOW/AnoCalib.
