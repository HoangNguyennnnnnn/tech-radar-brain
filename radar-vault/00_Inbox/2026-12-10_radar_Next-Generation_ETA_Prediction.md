---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13759
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Next-Generation ETA Prediction: Uncertainty-Aware Probabilistic Multi-Task Modeling for On-Demand Delivery

> Nguồn: https://arxiv.org/abs/2612.13759 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13759v1 Announce Type: new 
Abstract: Accurate estimated time of arrival (ETA) prediction is central to on-demand delivery platforms, yet it must operate under rapid distribution shifts, heterogeneous geographies, merchant partners, and consumers, as well as long-tailed operational edge cases. At marketplace scale, ETAs represent a promise, where even small errors can compound into substantial impacts on consumer experience and operational efficiency.
We present DoorDash's next-generation ETA system, built on four contributions. First, a Feature-wise Linear Modulation (FiLM) based Base Model supporting point and probabilistic output heads. Second, a multi-task architecture that jointly produces consistent ETAs across surfaces and geographies. Third, we cast consumer-facing ETA window generation as a constrained optimization problem and decompose it into a two-layer architecture that separates accuracy-focused modeling from business-aware policy. Fourth, we pair probabilistic Base Models with an uncertainty-aware Decision Layer policy.
The system is deployed in production at DoorDash's global marketplace scale and validated through large-scale online A/B experiments. Against our historical tree-based baseline, the deployed Base Model iterations reduce prediction mean absolute error by 34.6%, improve on-time accuracy by 19.9%, and improve ETA consistency by 37.6%, accompanied by material annual improvements in Gross Order Value. Layering the uncertainty-aware Decision Layer policy on top raises the error reduction to 35.0% and the on-time-accuracy gain to 20.9% in shadow deployment; online A/B validation of that policy is the next step in its rollout.
