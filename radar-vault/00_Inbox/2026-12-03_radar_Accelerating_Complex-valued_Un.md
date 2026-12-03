---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02622
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Accelerating Complex-valued Uncertainty Estimation via Sparsity Exploration and Exploitation

> Nguồn: https://arxiv.org/abs/2612.02622 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02622v1 Announce Type: new 
Abstract: Magnetic resonance fingerprinting (MRF) estimates multiple tissue parameters from complex-valued signals and is increasingly explored for quantitative imaging in oncology and radiotherapy. Complex-valued neural networks (CVNNs) process these signals to predict tissue parameters while preserving the coupling between their real and imaginary parts, but their predictions are deterministic and cannot flag unreliable outputs. Bayesian complex-valued neural networks (BayesCVNN) provide uncertainty estimates at the cost of repeated stochastic inference. This work presents an algorithm-hardware co-design framework that exploits two types of sparsity in such models: Bayesian-layer sparsity, from making only a subset of layers Bayesian, and activation sparsity, from the dropout operations. A sparsity-aware exploration framework jointly searches Bayesian-layer configurations and dropout rates for real and imaginary parts. A customized FPGA accelerator employs column-wise sparse matrix-vector multiplication to turn the explored sparsity into latency reduction, with runtime-adaptable scheduling to accommodate hybrid layer types. Experiments conducted on the AMD VCK190 demonstrate the design achieves 1.09x to 3.25x speedup and 9.7x to 28.8x lower energy costs compared with GeForce RTX 3090 Ti GPU baselines, while consuming only 11.3% of the GPU's power.
