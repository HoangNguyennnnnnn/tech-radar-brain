---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47735
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# SingVL-S1: Unified Multimodal Decision Models with Efficient Shared-Prefix Parallel Inference

> Nguồn: https://arxiv.org/abs/2612.47735 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.47735v1 Announce Type: new 
Abstract: While large multimodal models excel at open-ended generation and reasoning, using them for frequent structured decision making remains inefficient due to autoregressive decoding. Building a unified multimodal decision model faces two core challenges: balancing the trade-off between bidirectional decision accuracy and shared-prefix efficiency across multiple questions, and developing effective training recipes to unify strong text reasoning and visual understanding into a single model. We introduce SingVL-S1, a family of open-source 4B and 27B multimodal decision models that unify Choice, Noul, and Score as single-token prediction. To train these models, we curate over 9.2M text and 5.5M multimodal examples and incorporate recursive data improvement for iterative data refinement. We then adopt a sample-train-merge paradigm with two-stage attention training and expert merging to integrate text and vision strengths into a unified model. At inference time, SingVL-S1 uses full bidirectional attention for single-question accuracy and switches to RI-Mask parallel execution with logical position alignment and per-branch state isolation to answer multiple shared-prefix questions in one forward pass. SingVL-S1 4B achieves state-of-the-art Decision Index Full scores of 59.35 on Text and 71.18 on Vision, surpassing the strongest 4B Vision baseline by 3.3 points, and ranks first across five external public benchmarks with a 78.47 overall average. On a single accelerator with a 10,000-token context and ten questions, RI-Mask reduces median local API latency from 2,452.4 ms to 1,061.1 ms, delivering a 2.31x speedup over prefix-cached batching and a 9.13x speedup over serial inference.
