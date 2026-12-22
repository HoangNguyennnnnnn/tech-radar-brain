---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29844
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Masked Pretrained CNN for Few-Shot High-Fidelity Fluid Dynamics Prediction

> Nguồn: https://arxiv.org/abs/2612.29844 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29844v1 Announce Type: new 
Abstract: High-fidelity fluid dynamics simulations are critical for understanding complex physical phenomena but are often prohibitively expensive to compute. Recent progress in deep learning has shown that neural networks can serve as surrogate models for such simulations, yet their accuracy typically relies on large amounts of high-fidelity training data. We propose a self-supervised framework that leverages inexpensive, domain-specific low-fidelity simulations to pretrain neural networks for downstream high-fidelity prediction. Our approach employs masked pretraining on low-fidelity data to learn representations of flow patterns, followed by fine-tuning with only a small number of high-fidelity examples. We evaluate this strategy on benchmarks including two realistic engineering problems: airfoil and wind-farm flows. With eight high-fidelity training instances, pretraining reduces whole-domain density and energy reconstruction errors in the airfoil problem by 35.19% and 35.94%, respectively. In the wind-farm problem, it reduces whole-domain velocity reconstruction error by 13.22% with only one high-fidelity training instance. Furthermore, under the architectures and training settings evaluated here, the mask-pretrained CNN outperforms the pretrained Transformer in full-field reconstruction. This advantage may reflect the benefits of convolutional inductive biases, such as locality and translational equivariance, for modeling fine-scale flow structures.
