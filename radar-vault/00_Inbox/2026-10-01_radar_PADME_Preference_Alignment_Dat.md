---
type: rss-capture
created: 2026-10-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.36086
published: "Wed, 30 Sep 2026 00:00:00 -0400"
---

# PADM\'E: Preference Alignment Data Synthesis for Meta-Evaluation of LM Agent Evaluators

> Nguồn: https://arxiv.org/abs/2609.36086 · 📅 Wed, 30 Sep 2026 00:00:00 -0400

arXiv:2609.36086v1 Announce Type: new 
Abstract: Language models are frequently employed to evaluate other language models. An LM evaluator scoring agentic behaviors across multiple criteria is valuable, provided that its decisions align with human judgment. We call the problem of evaluating this alignment Meta-Evaluation. Tackling it directly is difficult: collecting human data is expensive, absolute scoring is hard to align, and using an LM meta-evaluator recurses the question of trustworthiness. We adopt a reformulation of meta-evaluation as a preference judgment problem: rather than comparing human and LM evaluator scores of a trajectory, we ask whether their implied preferences align. Building on this, we introduce PADM\'E, a data synthesis method that generates reliable criterion-based meta-evaluation data for agentic settings. PADM\'E uses only small language models, requires no human involvement during evaluations, and operates under a low computational budget. We build a prototype of PADM\'E and synthesize a dataset of 1,000 samples across four agentic domains and three evaluation criteria. Human validation on a 150-sample subset demonstrates that PADM\'E improves agreement with human judgment from 73% to 85% over a naive baseline. Meta-evaluating 25 common models with our dataset demonstrates the correlations between evaluation performance and scoring granularity, leniency, and model size, among other factors.
