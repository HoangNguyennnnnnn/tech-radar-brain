---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43259
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# You Cannot Distill What You Cannot See: Fast Pre-LLM Visual Token Routing for Multimodal LLMs

> Nguồn: https://arxiv.org/abs/2612.43259 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43259v1 Announce Type: new 
Abstract: Visual token pruning reduces prefill cost in multimodal large language models yet often impairs fine-grained reading. Our controlled diagnostics identify the loss of visual evidence during pruning as a major bottleneck. In output-level on-policy distillation, full-view supervision improves reading accuracy over same-view supervision but increases object hallucinations when the student's pruned input is held fixed. We introduce ForeRoute, a lightweight pre-LLM router that shifts full-view supervision upstream to visual token selection. With the backbone frozen, we train the router offline by distilling middle-layer attention from questions and reference answers, eliminating the need for online rollouts. At inference, given only the image and question, the router fuses predicted relevance with visual saliency for parallel top-K selection and local merging. Across three MLLMs at 35% retention, ForeRoute retains 96.5%-98.8% of unpruned VQA performance, outperforming other pre-LLM pruners on average and data-matched output distillation on reading tasks. On a single RTX 4090, median compression time remains below 12.9 ms on benchmark inputs, and ForeRoute achieves up to a 3.54x speedup in time to first token at 20% retention. Source code will be released.
