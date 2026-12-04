---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.41324
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# InfiX-V1: New Progressive Training Paradigm towards Cost-Efficient Frontier Intelligence

> Nguồn: https://arxiv.org/abs/2611.41324 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2611.41324v2 Announce Type: replace 
Abstract: We introduce PACE (Progressive Adaptive Cognitive Expansion), a new cost-effective training paradigm that adapts the learning pace to a model's evolving capacity rather than training with a fixed model architecture and data schedule from the start. PACE mitigates late-stage learning slowdown from fixed model capacity through three co-designed pillars. First, InfiGrow incrementally expands model width and depth during pre-training; under matched compute budgets, our Growth Scaling Law experiments show that it consistently outperforms training with a fixed model scale. Second, InfiCoscale co-scales training data diversity, difficulty, and quality in step with each growth stage, avoiding wasted compute on data mismatched to current model capacity. Third, InfiEPFlow provides system-level expert-parallel load balancing scheme that jointly optimizes computation and communication, improving training efficiency by 8% over force balancing while maintaining strict compute balance. Through four successive growth steps under PACE, we train InfiX-V1, a Mixture-of-Experts (MoE) model with 209B total and 14B activated parameters at remarkably low cost. InfiX-V1-base achieves state-of-the-art performance, surpassing DeepSeek-V4-Flash-Base and MiMo-V2.5-Base; following post-training, InfiX-V1-preview outperforms DeepSeek-V4-Flash (0731), and matches DeepSeek-V4.1-Flash (1017) across several domains. Ultimately, InfiX-V1 delivers roughly 8x higher intelligence per compute than the best competing model, demonstrating that frontier capabilities can be achieved far more efficiently on a paced training path.
