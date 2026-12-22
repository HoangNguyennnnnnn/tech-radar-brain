---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29764
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# How Many Adapters Does a Mixture-of-Experts Model Need? Shared Expert Adapters for Efficient Tuning and Multi-Tenant Serving

> Nguồn: https://arxiv.org/abs/2612.29764 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29764v1 Announce Type: new 
Abstract: In Mixture-of-Experts (MoE) models, the expert layers hold most of the parameters and should therefore be the main target of parameter-efficient fine-tuning. The most natural way is to apply low-rank adaptation (LoRA) to each expert, giving every expert its own adapters trained on the tokens it received. However, pretrained MoE routers distribute downstream tokens highly unevenly, leaving many of these adapters with too few tokens to be learned reliably. To address this, we study shared expert adapters, which share one adapter across a group of experts and train it on the aggregated tokens of the entire group. We analyze this sharing structure from a bias-variance perspective and show that, at typical fine-tuning scales, the trade-off favors far fewer adapters than the number of experts. In particular, simply sharing one adapter among the experts on each expert-parallel (EP) device, which we call ShLoRA, already matches or outperforms per-expert LoRA with 16-32$\times$ fewer expert-adapter parameters across data scales, training regimes, evaluation domains, and model families. The device-level sharing also benefits multi-tenant serving the most: all tokens of a tenant on a device use the same adapter weights, and each tenant occupies far less adapter memory. Exploiting this structure, our serving kernel computes the adapters 3-14$\times$ faster than the MoE-LoRA operator in vLLM, and ShLoRA achieves up to 5.5$\times$ higher decode throughput.
