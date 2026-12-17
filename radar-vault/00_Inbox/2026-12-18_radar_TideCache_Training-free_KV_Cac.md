---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26137
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# TideCache: Training-free KV Caching for Insertion-Deletion Editing in Diffusion Language Models

> Nguồn: https://arxiv.org/abs/2612.26137 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26137v1 Announce Type: new 
Abstract: Diffusion language models (DLMs) offer a competitive non-autoregressive approach to text generation, but their iterative denoising process is computationally expensive, prompting recent studies to accelerate inference by reusing key-value states across denoising steps. While standard KV caching works well for static sequences, it fails for a growing class of variable-length DLMs that dynamically insert and delete tokens during generation. We observe that because any mid-sequence edit shifts the absolute positions of previously cached tokens, the resulting invalidation of their rotary phase significantly disrupts downstream predictions and severely degrades accuracy. To address this limitation, we propose TideCache, the first training-free KV caching architecture specifically designed for insertion-deletion editing in variable-length DLMs. TideCache eliminates the two primary sources of cache staleness introduced by length modifications by applying an exact position correction that re-rotates the phase of each cached token to its updated index, alongside a content correction mechanism to refresh representations drifting from bidirectional context edits. Evaluated on two distinct regimes of variable-length generation, TideCache cuts generation FLOPs by up to 8.5$\times$ while staying within 1.2 points of full recomputation on code infilling, and reduces edit-phase FLOPs by 3.5-4.2$\times$ at a cost of at most 1.1 points on iterative editing.
