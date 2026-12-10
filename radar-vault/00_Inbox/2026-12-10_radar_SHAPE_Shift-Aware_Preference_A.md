---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13760
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# SHAPE: Shift-Aware Preference Alignment for Probabilistic Time Series Forecasting

> Nguồn: https://arxiv.org/abs/2612.13760 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13760v1 Announce Type: new 
Abstract: Probabilistic time series forecasting (PTSF) is critical for risk-sensitive applications, as it aims to provide accurate predictions with reliable uncertainty estimates. However, real-world PTSF often faces distribution shift, where future temporal dynamics deviate from historical observations, making it difficult for predictive distributions to remain both accurate and calibrated. Recent conditional diffusion models address distribution shift by adapting conditioning mechanisms, denoising priors, or terminal distributions. Yet their standard supervised denoising objectives primarily specify what the model should fit and provide limited guidance on which shifted predictive modes to discourage. To address this issue, we rethink distribution shift in PTSF from a preference alignment perspective and propose SHAPE, a novel SHift-Aware PrEference alignment framework. By learning preference signals between ground-truth future time series and distribution-shifted alternatives, the framework optimizes a reference-anchored preference objective derived from direct preference optimization. It further decomposes the preference signal into patch-wise objectives to provide fine-grained guidance for mitigating temporally localized shifts. SHAPE requires only a pretrained conditional diffusion forecaster and introduces no additional candidate generation or pair construction at test time. Our extensive experiments on nine real-world multivariate forecasting benchmarks show that SHAPE achieves the best CRPS (continuous ranked probability score) on seven datasets, with particularly consistent gains under high-shift regimes.
