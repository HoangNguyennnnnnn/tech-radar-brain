---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17569
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Mix Once, Learn Together: Budgeted Latent Mixing for One-Shot Federated Learning

> Nguồn: https://arxiv.org/abs/2612.17569 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17569v1 Announce Type: new 
Abstract: One-shot federated learning aggregates client information in a single communication round. Compact feature summaries reduce transmission costs but may omit information useful for classification. We propose FedLatMix, a generator-free framework combining budgeted latent mixing with knowledge distillation. Clients train affine classifiers on normalized frozen-encoder features and transmit sampled feature midpoints with classifier parameters. The server generates source-client soft targets and trains a global classifier through confidence-weighted distillation, without public proxy data or synthetic-example optimization. Across six datasets, three CNN encoders, and three heterogeneity levels, FedLatMix achieves the highest mean accuracy in 48 of 54 settings against three statistical baselines. On CIFAR-100 with ResNet-18 under severe heterogeneity, it reaches 67.17%, exceeding the strongest of these baselines by 10.59 percentage points. Controlled comparisons show that randomized interpolation approaches unmixed-transfer accuracy, while fixed midpoints reduce measured information leakage at an accuracy cost. Non-private FedLatMix remains vulnerable to membership inference; optional differential privacy extensions quantify additional privacy--utility trade-offs.
