---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29482
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# DownViT: A CRPS-Based Alternative to Generative Models for Climate Precipitation Downscaling

> Nguồn: https://arxiv.org/abs/2612.29482 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29482v1 Announce Type: new 
Abstract: Generative deep learning methods have recently shown promising results in precipitation downscaling, particularly in their ability to reproduce extremes and fine-scale spatial structures. However, these methods typically require extensive hyperparameter optimization and substantial computational resources. We propose DownViT, a simple CRPS-based ensemble extension of a Vision Transformer that injects stochasticity by concatenating noise across different layers of the architecture, thereby transforming a deterministic downscaling architecture into an ensemble generator. Ensemble members are obtained from independent forward passes, avoiding the iterative inference required by methods such as diffusion models. To enhance spatial consistency, we adopt an augmented CRPS loss function combining grid-box and spectral terms through a weighting factor. Comparisons with state-of-the-art downscaling models from the CORDEX-ML-Bench show that DownViT reliably reproduces precipitation extremes, preserves spatial coherence across precipitation regimes, and achieves performance comparable to that of more complex generative approaches. Furthermore, the architecture scales naturally with model size and supports multivariable extensions, providing a computationally efficient and extensible framework for probabilistic precipitation downscaling.
