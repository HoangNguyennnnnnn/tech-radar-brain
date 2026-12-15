---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18093
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# FATES: Training-Free Multi-Scale Evidence Aggregation for Time-Series Anomaly Detection

> Nguồn: https://arxiv.org/abs/2612.18093 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18093v1 Announce Type: new 
Abstract: Multivariate time-series anomaly detection (TSAD) is important for monitoring complex systems, where anomalies may involve channel variability, cross-channel dependencies, or local temporal patterns. Training-based methods achieve strong performance but often require per-series optimization. Classical training-free detectors avoid this optimization but trail the strongest learning-based methods. We propose FATES, a training-free multi-scale evidence aggregation method for time-series anomaly detection. FATES scores windows using three reference-relative statistics, which we call witnesses: marginal variance deviation, the squared norm of each window's residual from a low-rank subspace estimated from reference windows, and subsequence-shape novelty. At each of four scales, FATES smooths and standardizes the witness responses, averages the two largest, and combines the scale scores using fixed weights. FATES requires neither per-series gradient optimization nor external pretraining. On the 180-series evaluation split of TSB-AD-M (17 source datasets), FATES achieves a five-seed mean VUS-PR of 0.4968, the highest among 25 methods. Paired per-series testing finds no statistically significant difference from training-based AxonAD. FATES's mean VUS-PR is 9.9% higher than ExCal's (0.4520), the strongest training-free baseline. This margin is descriptive because ExCal has no per-series results. The reported result uses transductive batch calibration. Cross-fitted reference-only calibration yields a lower score.
