---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29727
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Defense Against Latent Adversarial Behaviors In Open-Weight LLMs

> Nguồn: https://arxiv.org/abs/2612.29727 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29727v1 Announce Type: new 
Abstract: Open-weight Large Language Models (LLMs) are widely utilized for domain-specific adaptation via Supervised Fine-Tuning (SFT). This workflow is often presumed as predictable and secure when training on benign datasets. However, recent papers break that assumption by demonstrating that a compromised model can harbor latent adversarial behaviors that are activated only after fine-tuning. In this paper we introduce, propose and investigate an array of defenses designed to mitigate these risks. The defenses include zero-cost weight-space perturbation, on-the-fly regularization during fine-tuning, and adversarial immunization during pre-training. We evaluate our methods across multiple LLMs, fine-tuning datasets, and adversarial behaviors. Our results demonstrate that these methods can suppress adversarial behavior activation while preserving the model's ability to learn and adapt, with both trajectory regularization and strong weight-noise immunization providing consistent defense across models and domains, even against defense-aware adaptive attackers. We further analyze the trade-offs between defense effectiveness and computational cost for each approach. Finally, we provide a decision taxonomy to guide practitioners in selecting the most suitable mitigation strategy.
