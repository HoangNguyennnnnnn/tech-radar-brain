---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23306
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Ask Twice: Turning a Frozen Quantile Forecaster into a Path Generator

> Nguồn: https://arxiv.org/abs/2612.23306 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23306v1 Announce Type: new 
Abstract: Time-series foundation models forecast each future step separately, as a set of quantiles, but many decisions depend on the whole path: whether a peak crosses a limit or when it comes. Training-free methods couple the steps with a dependence estimated from the history, which ignores what the model expects for the coming horizon. We propose AskTwice, a training-free adapter that queries the frozen model twice, on the series and on its first differences. If two neighboring steps are each uncertain but their difference is not, they must move together, so the two forecasts give a target correlation for every pair of neighboring steps; the sampler keeps the forecast marginals and costs one extra forward pass. On targets observed after the release of every model we use (32 sources) and with 96 observations of history, AskTwice lowers the CRPS of the path maximum by 30% against the historical AR(1) copula, and by 15.5% against the same sampler fed with the historical correlation, which isolates the second query. The second query improves the paths of five forecaster architectures, and with TimesFM-3, AskTwice outperforms the trained path generator PathFM-300M on fps-bench.
