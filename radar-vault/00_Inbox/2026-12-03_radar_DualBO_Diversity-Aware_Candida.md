---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02673
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# DualBO: Diversity-Aware Candidate Generation and Semantics-Behavior Coupled Bayesian Optimization for Prompt Search

> Nguồn: https://arxiv.org/abs/2612.02673 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02673v1 Announce Type: new 
Abstract: Black-box prompt optimization is limited by both the quality of generated candidates and the reliability of candidate selection. Direct reflection-based rewriting often produces similar local variants, restricting the search space available to the optimizer. Meanwhile, Bayesian optimization (BO) based only on prompt behavior over a small minibatch can exhibit high posterior uncertainty when observations are sparse. We present DualBO, a prompt-search framework that addresses both limitations. First, staged strategy-oriented generation proposes distinct rewriting strategies before instantiating them as prompt candidates, reducing average pairwise F1 from 0.68 to 0.32. Second, a dual-view Gaussian Process surrogate combines task-grounded correctness vectors with semantic prompt embeddings for more stable candidate selection. Experiments over 10 runs on ETHOS, ARC, MMLU-Pro, and HotpotQA show that DualBO consistently outperforms behavior-only and semantic-only BO and is competitive with reflection-based optimizers while using substantially fewer model calls. Code for our work is available at: https://github.com/manulife-ai/dualbo.
