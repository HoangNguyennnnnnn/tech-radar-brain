---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18021
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Sample-Wise Optimisation Geometry for Discovering Domain Specialists Around Pretrained Models

> Nguồn: https://arxiv.org/abs/2612.18021 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18021v1 Announce Type: new 
Abstract: Adapting pretrained models to specialised tasks typically relies on fine-tuning or post-training, while recent alternatives explore local weight perturbations to discover task-specific variants. However, such exploration is largely unguided, requiring extensive candidate evaluation and costly inference-time ensembles. We propose Sample-Wise Optimisation Geometry for Specialist Discovery (SWOGS), which reframes local model adaptation as a geometry-guided specialist discovery problem. By analysing sample-wise gradients at a pretrained anchor, SWOGS identifies recurring modes of local specialisation, quantises them into data-supported perturbation directions, and selects compact specialist sets using held-out data. This replaces random neighbourhood exploration with targeted discovery informed by downstream loss geometry. We evaluate SWOGS across 44 medical VQA datasets spanning eight imaging modalities and five vision-language models, alongside 12 additional benchmarks covering open-ended medical QA, radiology report generation, general visual reasoning, and text-only mathematics. SWOGS consistently outperforms unguided perturbation baselines, with controlled ablations demonstrating the importance of geometric mode discovery. On Qwen2-VL-2B, SWOGS achieves a mean accuracy improvement of 6.94% over Neural Thickets with an 11.3x reduction in discovery time. These findings establish sample-wise loss geometry as an effective basis for specialist discovery across diverse tasks and architectures.
