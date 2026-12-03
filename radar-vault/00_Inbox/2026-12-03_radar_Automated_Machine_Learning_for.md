---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02739
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Automated Machine Learning for Time-Series Early Warning Systems: Separating Signal from Mirage Alarms

> Nguồn: https://arxiv.org/abs/2612.02739 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02739v1 Announce Type: new 
Abstract: Operational early-warning systems must forecast rare, high-consequence regime transitions across multi-site longitudinal panels under strict false-alarm budgets. Although chronological train-test splits are widely treated as sufficient protection against look-ahead bias, multi-table operational pipelines routinely violate decision-time filtration measurability ($\mathcal{F}_{s,t-h}$) during iterative or automated model search. We conduct a forensic audit and causal re-benchmarking across 14 development rounds and six ML paradigms (spatiotemporal GBDTs, simplex ensembles, automated feature-search boosters, slope-specialist stacks, hybrid state-space stacks, and graph/sequence neural networks) on a 6.8-year, 72-site, 23,589-site-week marine production panel (131,799 log records), paired with an open-source synthetic benchmark (SynthFleet-72). First, we formalize seven operational pathologies that survive chronological splitting and unit tests, revealing a two-sided audit bias: subtle measurability leaks (target-period denominator shrinkage, reactive-as-scheduled logs, legacy-feature concatenation, ex-post threshold calibration, and ongoing-episode persistence) inflate tree and ensemble scores, while silent bugs (single-step neural ODEs, unmasked inactive units, holdout scale breaks, and curriculum mismatches) starve neural baselines. Second, we introduce TEP-Audit, a four-stage verification protocol flagging 2.5% to 34.4% leaking features pre-audit and 0.0% post-fix. Third, under zero-leak rescoring on uncensored opening-stock outbreak onsets ($N=46$), spatiotemporal lag-climatology GBDT (ST-Panel-GBDT) achieves 54.3% recall at matched 5.0% false alarms vs. 32.6% for persistence (McNemar $p=0.021$, $\mathrm{pAUC}_{[0.01,0.10]} = 0.525$ vs. $0.327$), driven by 16-week lag-climatology context, native missingness routing, and 5-20 km spatial contagion.
