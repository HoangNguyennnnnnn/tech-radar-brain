---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18035
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Spectral Test-Time Adaptation for Multivariate Time Series Forecasting

> Nguồn: https://arxiv.org/abs/2612.18035 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18035v1 Announce Type: new 
Abstract: Deep learning for time series forecasting (TSF) often suffers from performance degradation due to non-stationary distribution shifts. Existing Test-Time Adaptation (TTA) methods, typically limited to local time-domain affine transformations, face two fundamental challenges: (1) Spectral Entanglement, where structural shifts in trend and seasonality are intertwined with noise in the time domain, hindering effective calibration; and (2) Spatial Maladaptation, where channel-independent strategies overlook dynamic correlations among multivariate series. To address these limitations, we propose FreTA (Frequency-domain Test-Time Adapter), a novel parameter-efficient framework that adapts to distribution shifts via global spectral shaping. FreTA utilizes a Legendre Trend Adapter and a Spectrum Shaper to separately model low-order structural corrections and frequency-specific patterns. Furthermore, it incorporates a low-rank Spectral Cross-Variate Mixer to capture inter-channel dependencies while maintaining minimal overhead. Operating as a plug-and-play module, FreTA adapts frozen pre-trained models with negligible computational cost. Extensive experiments across 144 configurations show that FreTA reduces MSE by 9.70% on average over frozen backbones and consistently outperforms existing TSF-TTA baselines.
