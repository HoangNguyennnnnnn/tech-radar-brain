---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31818
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# LACONIC: Scaling Up Pathology Visual-Language Pretraining Data with Numerous Images and Limited Captions

> Nguồn: https://arxiv.org/abs/2612.31818 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31818v1 Announce Type: new 
Abstract: Pathology Vision-Language Models (VLMs) are limited by the scarcity of high-quality image--caption pairs. Similarity-based pseudo-labeling transfers captions to unlabeled images, but visual proximity does not always reflect pathological semantics: visually distinct images can share semantics, while visually similar images can have inconsistent descriptions. We address this mismatch with LACONIC, or Low-frequency grAph-induced CanONIcal CLIP. Frozen visual features define a high-affinity graph for each batch, and the graph's retained low-frequency structure regularizes CLIP training on large unlabeled image collections. Placonic, trained with publicly available 871K captioned and 221M unlabeled images, achieves the best average performance among comparable-size pathology CLIP models over 17 zero-shot evaluation settings from 16 datasets, spanning Field-of-View and Whole Slide Image levels. Using the Placonic encoder, we train a Vision-Language Large Model (VLLM) whose overall accuracy across the tested PathMMU benchmarks matches the reported human specialists' level.
