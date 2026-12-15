---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18087
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# LoRA Rank Allocation from a Searched Mixture of Three Layer Signals Gives No Gain over Uniform Rank: A Controlled Study

> Nguồn: https://arxiv.org/abs/2612.18087 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18087v1 Announce Type: new 
Abstract: Low-rank adaptation (LoRA) gives every adapted layer the same rank. Several methods instead distribute a rank budget by an estimate of layer importance. We introduce and test one such design, task-specific dynamic LoRA (TSDLoRA). It scores each layer before fine-tuning by attention entropy, a gradient norm and a rollout increment. Searched weights mix the three signals, and rank goes to the query and value projections. The primary evaluation uses eight commonsense tasks, three decoders of 1-1.5B parameters, five seeds and a holdout split unseen by the search. TSDLoRA trains half the adapter parameters of LoRA. It is less accurate on 22 of 24 pairs, by 2.23 points on average. Control arms split this difference into three steps. Uniform rank on the same projections is 0.28 points above the searched allocation (p = 0.036, not significant after correction). LoRA at rank 4 on all four attention projections has the same parameter count and adds 0.89 points. The LoRA baseline at rank 8, with twice the parameters and its own training settings, adds 1.06. On 11 encoder pairs the allocation is 1.05 points below uniform rank, and one pair supplies 66 percent of that. The gradient and rollout signals order the layers by depth in opposite directions, the rollout signal largely by construction. In this study the searched allocation therefore gives no gain over uniform rank. The experiments do not separate rank from the update scale that changes with it, and they do not identify the cause.
