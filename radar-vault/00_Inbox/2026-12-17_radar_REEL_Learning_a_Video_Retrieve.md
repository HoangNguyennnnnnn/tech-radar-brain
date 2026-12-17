---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23739
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# REEL: Learning a Video Retriever to Match Event Order and Local Content

> Nguồn: https://arxiv.org/abs/2612.23739 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23739v1 Announce Type: new 
Abstract: A video search query may specify the order of events or describe only local content, rendering it partially relevant to a video. Embedding models built on multimodal large language models (MLLM embedders) compress each query and video into a single global embedding, typically the hidden state at a designated token, and rank videos by the cosine similarity between these embeddings (global similarity). Our diagnosis shows that global similarity struggles with event-order discrimination and partial-relevance retrieval, whereas order and local similarity computed from query token and video segment representations of the same embedder complement it. We propose REEL (REtrieval with Event order and Local content), which trains the embedder to strengthen local similarity, sharpen order similarity with negative queries that reorder the same events, and keep the distribution of global similarity close to that of the original embedder. Lightweight adaptive similarity fusion then combines them according to the query and its candidate videos. For WeMM-Embedding-2B, REEL improves event-order discrimination by up to 19.2 on VideoComp and partial-relevance retrieval by 10.7 in downstream CoM$^2$ temporal grounding mIoU, with consistent gains across different backbones and model sizes.
