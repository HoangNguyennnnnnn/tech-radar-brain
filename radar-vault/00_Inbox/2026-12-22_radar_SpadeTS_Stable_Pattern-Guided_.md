---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29960
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# SpadeTS: Stable Pattern-Guided Delay Estimation for Multivariate Time Series Forecasting

> Nguồn: https://arxiv.org/abs/2612.29960 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29960v1 Announce Type: new 
Abstract: Multivariate time series forecasting underpins applications ranging from traffic flow prediction and energy management to air quality monitoring. Accurate prediction requires modeling not only the strength of dependencies among variables, but also the delays at which these dependencies take effect. Existing methods, however, often estimate delay effects from instantaneous observations, overlooking the stable structures that govern how delays emerge and persist over time. To address this limitation, we propose \textbf{SpadeTS}, a stable pattern-guided delay estimation framework that models delay effects by explicitly incorporating inter-variable propagation structures and intra-variable periodicity. Specifically, we introduce two modules: a \textbf{Propagation Delay Graph}, which identifies sparse and pair-specific lags across variables and adaptively models their signed effects; and a \textbf{Periodic Delay Bias}, which partitions the input according to periodic structure and applies a learnable cyclic delay kernel to capture intra-variable delays from local temporal proximity and periodic recurrence. Comprehensive experiments on 10 datasets demonstrate the effectiveness of SpadeTS, showing an average MSE improvement of 10.44\% over the strongest baseline.
