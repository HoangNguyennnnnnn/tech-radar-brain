---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31600
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Two-Matrix Transformation: Post-Training Quantization for Dual-Valued Networks

> Nguồn: https://arxiv.org/abs/2612.31600 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31600v1 Announce Type: new 
Abstract: Post-training quantization is widely used to compress large neural networks, and rotation-based methods such as QuaRot, SpinQuant, and FlatQuant are effective for real-valued transformer models. Dual-valued (hypercomplex) networks use dual-number arithmetic for parameter efficiency, but they raise two PTQ questions that are absent in real-valued models: how to define a FlatQuant-style transformation in dual algebra, and how to quantize the coupled real and dual branches. We introduce Two-Matrix Transformation (TMT), a post-training quantization method that extends FlatQuant as a dual-linear reparameterization with learnable matrices $P_r$ and $Q_d$. On dual BERT W3A3, quantizing the real and dual branches with separate activation quantizers is the single largest factor, adding 9.11 Avg-5 points over a joint quantizer (95% CI 8.99-9.24). On top of this branch-aware quantizer, attention-only TMT reaches 81.17 Avg-5 under task-standard metrics, improving over direct-inverse FlatQuant by 2.38 points (95% CI 2.08-2.69); QuaRot- and SpinQuant-style baselines remain competitive within limited-seed uncertainty.
