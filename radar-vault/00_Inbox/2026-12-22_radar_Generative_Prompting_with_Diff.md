---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29596
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Generative Prompting with Diffusion for Recurring-Domain Continual Adaptation

> Nguồn: https://arxiv.org/abs/2612.29596 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29596v1 Announce Type: new 
Abstract: Continual Test-time Adaptation (TTA) addresses sequential out-of-distribution scenarios with unlabeled data but overlooks long-term and recurring in-distribution aspects of the real world. Therefore, we introduce Lifelong Continual Adaptation, which enables models to efficiently retrieve domain-specific knowledge when encountering in-distribution data streams with sequential and recurring domains. We found that optimization-based Continual TTA methods underperform on the proposed problem due to two major pitfalls: 1) these methods exhibit instability when adapting to long-term recurring domains due to error accumulation from unsupervised parameter updates; 2) updating the model's parameters is expensive and impractical for resource-constrained devices. To address these challenges, we propose a diffusion-based prompt generation method (DiffPrompt). Specifically, instead of continually optimizing the foundation model, we generate domain-specific prompts to adapt its frozen knowledge towards that domain. We use a conditional diffusion model to learn a prompt-space distribution for various domains. During testing, the diffusion model generates prompts for the current domain conditioned on the incoming batch of data, facilitating the continual adaptation of the foundation model. Our experiments demonstrate that DiffPrompt enables stable and efficient deployment in practical scenarios involving sequential and recurring domains.
