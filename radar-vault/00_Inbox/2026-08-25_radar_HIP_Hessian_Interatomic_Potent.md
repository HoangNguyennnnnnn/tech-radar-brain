---
type: rss-capture
created: 2026-08-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2509.21624
published: "Tue, 25 Aug 2026 00:00:00 -0400"
---

# HIP: Hessian Interatomic Potentials without derivatives

> Nguồn: https://arxiv.org/abs/2509.21624 · 📅 Tue, 25 Aug 2026 00:00:00 -0400

arXiv:2509.21624v4 Announce Type: replace 
Abstract: Molecular Hessians, the second derivatives of the potential energy, are fundamental to many workflows in computational chemistry. Usually, accurate Hessians are computationally expensive to calculate and scale poorly with system size, whether computed using quantum chemistry methods or machine-learning interatomic potentials (MLIPs). In this work, we introduce Hessian interatomic potentials (HIPs), a deep learning model that directly predicts Hessians without relying on automatic differentiation or finite differences. To do so, we construct SE(3)-equivariant, symmetric Hessians from irreducible representation (irrep) features up to degree $l$=2, computed by a graph neural network. HIP Hessians are one to two orders of magnitude faster, more accurate, more memory efficient, easier to train, and exhibit more favourable scaling with system size. We validate our predictions across a wide range of downstream tasks, demonstrating consistently superior performance in transition state search, geometry optimization, zero-point energy corrections, and vibrational analysis. We open-source the HIP code and model weights.
