---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14283
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Non-Stationary Multi-Armed Bandit Algorithms with Time Series Foundation Models

> Nguồn: https://arxiv.org/abs/2612.14283 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14283v1 Announce Type: new 
Abstract: Non-stationary bandit algorithms commonly require hyperparameters that encode the structure or rate of environmental change, and their empirical performance can be highly sensitive to these choices. Setting such hyperparameters typically requires either sufficient historical data or prior knowledge of the environment, both of which are often unavailable in practice. We investigate whether pretrained time series foundation models can enable robust decision-making across diverse non-stationary bandit environments without environment-specific hyperparameters. A central challenge is that time series foundation models are generally trained with complete time series, whereas bandit policies must select actions to maximize cumulative reward under partial, action-dependent feedback. We use pretrained time series foundation models to forecast each arm's next-step reward and act on the forecasts with a simple epsilon-greedy decision rule. Across environments constructed from synthetic processes and real-world time series datasets, we find that these simple policies can match or outperform a range of non-stationary bandit baselines when environment-specific tuning is not possible.
