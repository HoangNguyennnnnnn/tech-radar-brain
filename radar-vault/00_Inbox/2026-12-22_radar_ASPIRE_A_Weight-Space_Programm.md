---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29914
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# ASPIRE: A Weight-Space Programming System via Generalized Schur-Complement Absorption

> Nguồn: https://arxiv.org/abs/2612.29914 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29914v1 Announce Type: new 
Abstract: We propose ASPIRE, a mathematical framework for weight-space programming that uses the Schur complement to uncover and exploit functional redundancy in pretrained neural networks. Deep neural networks have long been regarded as black boxes, with their learned capabilities distributed and entangled across millions or billions of parameters. Even with full access to their weights, it remains difficult to determine where a new behavior can be written, how the corresponding weights should be modified, and how existing capabilities can be preserved. Our key insight is that even fully active neurons can be functionally redundant when their collective contribution can be reconstructed by other neurons. Building on this observation, we develop Generalized Schur-Complement Absorption (G-Schur), which quantifies the cost of vacating selected neurons and computes compensatory weight updates that minimize reconstruction error under a specified local objective. By accounting for downstream sensitivity and propagating compensation across layers, G-Schur provides a constructive mathematical approach to reorganizing dense neural networks and releasing localized programmable capacity. The vacated neurons can be removed for compression or repurposed to implement new computations. Through conditional activation and cross-layer signal routing, ASPIRE further enables the direct programming of context-dependent behaviors within existing network architectures. We demonstrate ASPIRE in 21 experiments and the results reveal a fundamental connection between compression and programming: the functional redundancy that allows a neural network to become smaller also provides the capacity to acquire new functions.
