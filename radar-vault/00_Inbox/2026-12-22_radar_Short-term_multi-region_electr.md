---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29763
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Short-term multi-region electricity demand forecasting using multitasking weight-tied recursive networks with deep ensembling

> Nguồn: https://arxiv.org/abs/2612.29763 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29763v1 Announce Type: new 
Abstract: Short-term electricity load demand forecasting across multiple interconnected regions is challenging and important for effective scheduling and demand management in smart grids. Yet, it is often carried out independently for each region and ignores the shared patterns that can be useful for more accurate forecasting. Using a shared architecture raises a new problem represented by negative transfer. Existing multitask approaches address this with mixture-of-experts routing, which adds parameters and architectural complexity. This paper introduces the Recursive Multitask Network (Rec.MTR) for multi-region, multi-horizon electricity demand forecasting that is parameterised by the ensemble size N. The proposed architecture replaces expert routing with weight-tied recursive blocks (looped transformer), allowing them to capture shared patterns across regions while improving forecasting performance. Rec.MTR uses a shared two-layer LSTM encoder with a weight-tied recursion block that uses gated residual updates. Each region receives its own feature-wise linear modulation conditioning and a dedicated prediction head. At N = 1, a single model (approximately 17,500 parameters) reduces the average test error of per-region baselines by 52% on five Australian NEM regions over three months of half-hourly data. At N = 5, five independently trained copies are averaged (DE-Rec.MTR), achieving the lowest error at all four forecast horizons and in sixteen of twenty region-horizon settings. A per-region transfer analysis confirms strictly positive transfer in all twenty region-horizon cells, while standard multitask backbones show negative transfer in four cells. The full ensemble totals about 87,500 parameters, comparable to five single-region models, yet delivers both higher accuracy and calibrated uncertainty estimates.
