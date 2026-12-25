---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2610.05269
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# A Unified Scaling Law for Time Series Foundation Models

> Nguồn: https://arxiv.org/abs/2610.05269 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2610.05269v2 Announce Type: replace 
Abstract: We develop a Unified Scaling Law to understand how model capacity and historical information support forecasting. Across different lookback lengths and forecast horizons, we analyze 18,768 experimental cells from 21 checkpoints on 23 dataset-frequency tasks spanning six domains. We fit a five-parameter law to forecast error relative to Seasonal Naive. In the fitted law, capacity gains increase with history, context gains diminish toward saturation, and horizon effects enter as a common shift. Fitted without Toto 2.0, the law predicts its 150 responses with a mean absolute percentage error of 11.53%. For the horizon-averaged capacity curves at input lengths 2048 and 4096, the corresponding errors are 1.09% and 1.50%. On a panel with complete histories, a simple rule based on training-set errors selects 4096 steps in all nine dataset folds. This halves the input budget relative to 8192 steps at similar average error on held-out datasets. A complementary analysis examines how forecasters retain information about a rule in trained weights or extract it from history through activations. Evaluation code and the main cell-level results are available at https://github.com/Fifthky/UniScale.
