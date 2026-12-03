---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02732
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# HAViST: Heterogeneous Audio-Visual Spatial-Temporal Distillation

> Nguồn: https://arxiv.org/abs/2612.02732 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02732v1 Announce Type: new 
Abstract: Efficient audio-visual perception is essential for real-time multimodal understanding in resource-constrained applications. To this end, audio-visual adaptation offers a lightweight solution, yet they typically learn cross-modal interactions separately for each task. Meanwhile, multimodal large language models (MLLMs) offer rich priors but are costly to deploy. We propose Heterogeneous Audio-Visual Spatial-Temporal distillation (HAViST), which distills a frozen MLLM's spatial-temporal and semantic knowledge into lightweight adapters and LoRA on frozen unimodal encoders. Direct distillation is difficult because teacher and student tokens differ in context and granularity. We place one bottleneck adapter per encoder stage to model cross-modal spatial interactions and temporal dependencies. Learnable resamplers reconcile token granularity, while spatial, temporal, and fusion losses align token features, inter-segment relations, and joint clip representations. After distillation, the same pretrained student is adapted with task-specific heads, without the teacher or resamplers. HAViST achieves 83.0% accuracy on AVE with 3.5% trainable parameters. The same distilled initialization transfers to segmentation and question answering, suggesting that MLLM priors can be reused across tasks with different spatial and semantic demands.
