---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14406
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Near-Balanced Signed Graph Learning & Filtering for Depression Score Prediction

> Nguồn: https://arxiv.org/abs/2612.14406 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14406v1 Announce Type: new 
Abstract: Recent studies have shown that strongly anti-correlated signals often induce nearly balanced signed graphs containing only a small number of inconsistent negative cycles (frustrations). However, existing methods do not learn such statistics as near-balanced signed graphs nor exploit this graph structure for signal filtering. We formulate an optimization that jointly learns a near-balanced signed graph and filters signals by alternating between balanced and frustrated graph components. Specifically, we build a generalized expectation maximization (GEM) framework that alternates between graph learning (M-step) and signal estimation (E-step). The M-step constructs a near-balanced graph from learned features and then regulates frustration, while the E-step denoises a signal by minimizing a graph Laplacian regularizer, alternating between low-pass filtering on the balanced component and solving a linear system for the frustrated component. Unrolling the resulting iterations yields a lightweight transformer-like neural network with direct correspondence to the underlying optimization steps. Applied to fMRI-based depression score prediction, our constructed network matches state-of-the-art (SOTA) performance while reducing parameters to fewer than 5% of SOTA methods, outperforming both positive and full-balanced graph models.
