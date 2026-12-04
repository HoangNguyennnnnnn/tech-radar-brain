---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03269
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Time Tells Difference: Temporal Mahalanobis-Guided Token Pruning in Large Video-Language Models

> Nguồn: https://arxiv.org/abs/2612.03269 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03269v1 Announce Type: new 
Abstract: Video Large Language Models (Video-LLMs) have shown strong capabilities in video understanding, but their inference cost increases rapidly with the number of input frames and visual tokens. Compared with static images, videos contain richer temporal dynamics as well as substantial spatial and temporal redundancy, making efficient token compression essential for scalable reasoning. We propose TimeTD, a training-free video token compression method that performs adaptive frame-wise budget allocation and intra-frame token selection under a fixed compression ratio. Specifically, we first measure frame-level temporal novelty using a bounded Hellinger score between the current-frame token distribution and the accumulated history, and use it to allocate frame-wise token budgets. We then rank tokens within each frame using Mahalanobis distance and retain the most discriminative ones for downstream reasoning. This design enables the model to preserve more tokens for structurally informative frames while filtering redundant content within each frame. We integrate the method into LLaVA-OneVision and LLaVA-Video in a plug-and-play manner, and evaluate it on LongVideoBench, Video-MME, NExT-QA, and MVBench. Remarkably, under a 25\% token budget, it achieves 101.0\% performance retention on LLaVA-OneVision, highlighting the effectiveness of jointly modeling inter-frame heterogeneity and intra-frame token distinctiveness for efficient Video-LLM inference.
