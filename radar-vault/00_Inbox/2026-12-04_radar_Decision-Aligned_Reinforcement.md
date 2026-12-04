---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03928
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Decision-Aligned Reinforcement Learning for Time-Series Foundation Models

> Nguồn: https://arxiv.org/abs/2612.03928 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03928v1 Announce Type: new 
Abstract: Operational systems use time-series foundation models (TSFMs) to plan staffing, compute, and energy, yet forecasts with similar accuracy can induce decisions with very different costs. We introduce DARL (Decision-Aligned Reinforcement Learning), which post-trains quantile-output TSFMs directly on the costs of the decisions their forecasts induce, querying the existing decision system as a black box. To turn quantile outputs into a trainable sampling policy, we propose quantile-guided exploration (QGE): the trainable model sets where to sample, while a frozen pretrained copy sets how widely to explore on each side, yielding complete forecast paths with differentiable log densities. Across call-center staffing, cloud allocation, and generator commitment with Moirai 2.0 and Chronos-2, DARL outperforms predictive fine-tuning in all six settings, reducing decision cost by 25.8% on average relative to the pretrained model, compared with 7.0% for fine-tuning.
