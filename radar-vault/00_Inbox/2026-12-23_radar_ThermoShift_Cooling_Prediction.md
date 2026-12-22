---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31877
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ThermoShift: Cooling Prediction and One-Step Policy Evaluation under Distribution Shift

> Nguồn: https://arxiv.org/abs/2612.31877 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31877v1 Announce Type: new 
Abstract: Building-control logs couple imperfect observations to actions that alter subsequent temperatures. This dependence complicates both prediction under changing conditions and evaluation of alternative actions. We present ThermoShift, a synthetic benchmark that combines hourly single-zone cooling trajectories with recorded action probabilities and matched one-step outcomes for three cooling levels. A resistance--capacitance model supplies an exact constant-forcing transition, while separate weather and sensor scenarios create distribution shifts across disjoint building groups. The matched outcomes define an oracle for policy evaluation at states visited by the logger. We derive thermal contraction and action-ordering properties, finite-horizon fault rates, and the conditions for importance-weighted estimation of this target. Experiments use 30 datasets of one million decisions each spanning five seeds, three exploration levels, and two logging modes. Gradient boosting achieves ordinary-test temperature MAE of 0.271$^\circ$C, increasing to 1.766$^\circ$C under sensor shift. Ridge has lower heatwave MAE than gradient boosting, 0.355$^\circ$C versus 0.619$^\circ$C. At the default exploration level, mean absolute IPS errors are 0.0021, 0.0280, and 0.0122 reward units on the ordinary, heatwave, and sensor tests, respectively. Eighteen timing trials include ten-million-decision generation with a median of 16.46 seconds and 2.000 GB of output in the measured environment. These results establish a reproducible setting for examining prediction robustness and one-step evaluation with known simulator outcomes.
