---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29920
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Decision-Aware Bayesian Active Learning with Strictly Proper Scores

> Nguồn: https://arxiv.org/abs/2612.29920 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29920v1 Announce Type: new 
Abstract: A label that substantially improves a probability estimate may leave the preferred action unchanged. How should a Bayesian active learner value a smaller improvement that changes the decision? We introduce DUSAL for classification with a finite set of actions and a specified utility for each action and outcome. DUSAL-Hard adds normalized Bayes value to the potential of a strictly proper score. The resulting score penalizes misreported probabilities in expectation by the sum of predictive divergence and scaled decision regret. Within the stated convex class, this identity determines the augmentation up to affine terms. Under exact Bayesian updating, the value of a label separates into expected predictive improvement and the expected value of acting on the new information. DUSAL-Soft can also distinguish updates that leave the preferred action unchanged. In controlled finite models, these mechanisms reduce decision regret and expose a trade-off with probability accuracy. On five public medical classification tasks, utility changes which labels are selected. Neither variant shows a cost reduction over the matched predictive rule, BEMPS, that survives Holm correction. Diversifying batches reduces cost for both Hard and BEMPS on three of four tasks. One of these tasks involves text, and its reconstructed split contains duplicate sentences across training and test sets. The results distinguish changes in label selection from improvements in decisions.
