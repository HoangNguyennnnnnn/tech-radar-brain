---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23087
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Asymmetric 2D Transform-Coding Autoencoders for Low-Compute LLM Weight Compression

> Nguồn: https://arxiv.org/abs/2612.23087 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23087v1 Announce Type: new 
Abstract: Compressing the weights of Large Language Models (LLMs) with learned autoencoders promises a single tiny shared codec instead of per-layer codebooks or heavy matrix factorizations. However, we identify two barriers that limit naive weight autoencoders: (1) continuous dimensionality-reducing bottlenecks (2x latent reduction in FP16) hit an information-theoretic approx 3.01 dB Signal-to-Noise Ratio (SNR) ceiling because trained LLM weight tiles are locally near-white rather than low-pass like natural images; and (2) standard Conv2d/ConvTranspose2d codecs require hundreds of multiply-accumulate operations (MACs) per reconstructed weight, making dequantization far costlier than microscaling formats such as MXFP6.
We propose 2D-TCAE (2D Transform-Coding Autoencoder), an asymmetric single-codec architecture shared across all target linear layers of an LLM. Offline, a depthwise-separable 2D Conv encoder (98.5 MACs/weight) predicts residual outlier-smoothing corrections around an orthogonal 4x4 Walsh--Hadamard backbone over 8x8 weight tiles (64 dimensions preserved), trained under Straight-Through Estimator (STE) quantization and variance-normalized NMSE loss. Online, a lightweight split-matrix nonlinear decoder combines grouped 1x1 convolutions, SiLU activation, a zero-MAC cross-group transpose shuffle, and the inverse 4x4 Hadamard transform in only 8.0 MACs/weight (of which 4.0 are multiply-free additions) using fewer than 5K codec parameters (4,784 trainable parameters) for the entire model. Across INT8 (8.25 BPW) and packed INT4 (4.25 BPW) regimes, 2D-TCAE bridges the gap between neural weight codecs and fast hardware-friendly quantization.
