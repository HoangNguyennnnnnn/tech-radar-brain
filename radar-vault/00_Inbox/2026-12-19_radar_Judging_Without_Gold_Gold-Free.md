---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28080
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Judging Without Gold: Gold-Free Estimation of LLM-Judge Accuracy and Its Failure Modes

> Nguồn: https://arxiv.org/abs/2612.28080 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28080v1 Announce Type: new 
Abstract: LLM judges are how evaluation scales, but the judges' own accuracy is usually asserted rather than measured, because gold labels are exactly what the judge was meant to replace. Classical crowdsourcing offers a way out: when several judges label the same items, Dawid-Skene estimation recovers each judge's confusion matrix, the class prevalence, and quality-weighted labels from the disagreement pattern alone. We ask when that transfer to LLM judge panels can be trusted. Simulations across panel sizes, item counts and prevalences show that five diverse judges over 400 items recover sensitivity and specificity to +/-0.026 on average, and that under a fixed label budget, four to five diverse judges on more items beat ten judges on fewer. On a real five-judge panel over 400 agent trajectories whose gold labels exist by construction, the gold-free estimates expose a flag-everything judge exactly (estimated specificity 0.000 against a true 0.000), rank all five judges correctly, and pin the production-default outcome judge within 0.04. They also fail exactly where theory predicts: a self-consistency ensemble agrees with its base judge at kappa = 0.962, and this correlated pair inflates its own sensitivity estimates by up to +0.139 while biasing prevalence by -0.105. The real panel's estimation error exceeds all 500 independent counterfactual panels with the same operating points, and simulations show the bias growing smoothly as one judge copies another. We distill this into a short auditing protocol (check the agreement matrix before the estimates; diversify judge families; read correlated clusters' estimates as upper bounds) and release judgepanel, a tested pure-NumPy library implementing all of it.
