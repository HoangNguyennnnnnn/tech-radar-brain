---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18311
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Routers Route Routers: Your MoE's Internal Router Is Secretly an External LLM Router

> Nguồn: https://arxiv.org/abs/2612.18311 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18311v1 Announce Type: new 
Abstract: Model routing selects a model from a pool of candidates for each query to balance answer quality and inference cost. Current routers rely on training-free priors from pretrained models (e.g., text embeddings) or predictors trained on limited labeled routing data. Yet recent benchmarks show that even advanced routers can underperform the best single model. Prior studies have shown that mixture-of-experts (MoE) models activate different experts across tasks and domains. This observation motivates our central hypothesis: a MoE's internal router can itself serve as an external LLM router.
Our experiments reveal three findings: (1) at the query level, routing patterns capture the capabilities a task requires, (2) at the response level, correct answers from different models elicit similar patterns of expert activation in deep MoE layers, and (3) at the model level, response routing patterns also reflect each model's writing style. More importantly, replacing text embeddings with MoE query routing patterns improves cost efficiency across all twelve advanced routers we evaluate.
Building on these observations, we introduce MoE-as-a-Router (MoER), a model cascade that uses query routing patterns to select an initial model and response routing patterns to decide whether to call another. MoER outperforms all baselines at the best single model's cost on all four benchmarks, with average gains of 2.6--4.9 pp on the four ID splits and 1.7--3.4 pp on the three OOD splits. At 95% of the best single model's score, MoER saves 79.8% in generation and verification costs on average, exceeding their savings by 4.6--45.1 pp.
