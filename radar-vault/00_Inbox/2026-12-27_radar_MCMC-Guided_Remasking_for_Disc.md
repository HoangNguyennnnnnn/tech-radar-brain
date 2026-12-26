---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.39913
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# MCMC-Guided Remasking for Discrete Diffusion: Bias-Controlled Parallel Inference

> Nguồn: https://arxiv.org/abs/2612.39913 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.39913v1 Announce Type: new 
Abstract: Masked diffusion models (MDMs) offer a promising alternative to autoregressive language models by enabling parallel token generation. Recent self-correction techniques, such as remasking, can improve generation quality, but their behavior under parallel token updates still remains poorly understood. In particular, the induced transition kernels can deviate from the desired sampling dynamics, undermining the motivation of diffusion-based generation. In this work, we introduce BReSC (Balanced Remasking with Staleness Control), a training-free remasking sampler grounded in a principled Markov chain Monte Carlo (MCMC) viewpoint. We identify two fundamental biases in parallel remasking: drift bias caused by unbalanced transitions, and a staleness bias caused by simultaneously updating coupled tokens from stale contexts. BReSC addresses these biases through an entropy-balanced remasking policy satisfying coordinate-wise detailed balance, together with an online optimization routine that reduces a staleness proxy by suppressing high-interference parallel updates. We theoretically characterize both biases under idealized assumptions, guiding the design of our practical sampler. We benchmark BReSC on OpenWebText unconditional generation and downstream LLaDA tasks against existing baselines.
