---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29854
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# No Expert Left Behind: Calibrating MoE Quantization from the Router Itself

> Nguồn: https://arxiv.org/abs/2612.29854 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29854v1 Announce Type: new 
Abstract: Mixture-of-Experts (MoE) architectures are central to scaling large language models, and post-training quantization (PTQ) is essential for their deployment. Methods such as GPTQ rely on calibration data to estimate per-expert Hessians, but in MoE this calibration faces two problems specific to its routing mechanism. (1) \textbf{Expert starvation}: the Router distributes tokens unevenly, leaving many experts with too few calibration samples for a reliable Hessian. (2) \textbf{Corpus-biased calibration}: a single corpus covers only part of each expert's activation directions, leaving the model fragile under distribution shift. We propose \textbf{FEED}, a calibration algorithm that generates synthetic tokens directly from Router weights, addressing both problems without any external corpus. The key idea is that the difference vector $w_i - w_j$ between two expert weights is the normal of their decision boundary, giving a data-agnostic direction that the Router assigns to expert $i$. An RMSNorm correction then matches these vectors to the scale of real hidden states, turning them into drop-in calibration tokens. Experiments across Mixtral, GPT-OSS, Qwen2, and Qwen3 MoE models show that FEED consistently outperforms GPTQ and MoEQuant under W3 quantization, with the largest gains under out-of-distribution (C4) evaluation.
