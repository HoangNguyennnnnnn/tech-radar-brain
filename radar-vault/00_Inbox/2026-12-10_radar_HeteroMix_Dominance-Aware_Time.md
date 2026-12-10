---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14203
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# HeteroMix: Dominance-Aware Time-Frequency Fusion for Heterogeneous Multivariate Time Series Forecasting

> Nguồn: https://arxiv.org/abs/2612.14203 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14203v1 Announce Type: new 
Abstract: In multivariate forecasting, channels may follow different patterns, and the balance between trend and periodic behavior may change over time within a channel. HeteroMix addresses this variation through parallel temporal and spectral forecasts without imposing a fixed additive decomposition. Both branches process channels independently with shared parameters. A gate derived from autocorrelation, spectral peak concentration, and entropy assigns a mixing weight to each channel and input window. A structural consistency loss penalizes errors in cross-period changes and forecast-horizon shape. We evaluate the model on seven long-horizon datasets, four traffic datasets, and controlled synthetic series. HeteroMix has the lowest reported average mean squared error (MSE) and mean absolute error (MAE) on four of the seven long-horizon datasets. At prediction horizon 96, it also has the lowest reported MSE and MAE on all four traffic datasets, although rankings vary at shorter horizons. In the locked synthetic experiment, the temporal branch has lower test MSE than the spectral branch in trend-dominant, periodic-dominant, and mixed windows. Adaptive fusion does not outperform the best validation-fitted fixed weight.
