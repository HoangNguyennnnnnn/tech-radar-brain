---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31876
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Transferring Interpretable Arithmetic Skeletons Across Scientific Equations

> Nguồn: https://arxiv.org/abs/2612.31876 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31876v1 Announce Type: new 
Abstract: Compact scientific approximators require architectures that capture how variables interact. We present a source-to-target framework that transfers interaction structures across scientific domains as a reusable finite bank of sparse neural architectures. Inspired by Kolmogorov-Arnold superposition, the framework represents multivariable interactions through sums and products connected by learnable unary functions. The architecture bank is constructed entirely from equations in other domains, without accessing the formula, samples or distribution of the target function. Its structures are then frozen, while unary functions are trained on target observations and validation selects an architecture. We introduce KS-inspired Interaction Envelope Synthesis (KS-IES), a clustering-and-merging constructor, and adapt three established structural methods as alternative constructors within the same framework. Experiments cover 80 equations across four held-out scientific domains and ten physics-informed partial differential equation problems. On the cross-domain benchmark, KS-IES achieves aggregate normalized test error of 9.949e9, compared with 2.157e-7 for the baseline, using mean selected trainable parameter counts of 205.01 and 28,013.80, respectively. On the differential equation benchmark, its aggregate error is 37.40 times lower and its mean parameter count is 139.18 times smaller than the same baseline. These results demonstrate that interaction structures learned from other scientific domains can support accurate, parameter-efficient approximation with an explicit arithmetic organization.
