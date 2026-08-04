---
type: rss-capture
created: 2026-08-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.28667
published: "Mon, 03 Aug 2026 00:00:00 -0400"
---

# Guarantees on Dynamical System Distinguishability for LLM Token Generation

> Nguồn: https://arxiv.org/abs/2607.28667 · 📅 Mon, 03 Aug 2026 00:00:00 -0400

arXiv:2607.28667v1 Announce Type: new 
Abstract: Recent work has shown that classifying large language models (LLMs)' responses can be distinguished by modeling token embeddings as trajectories of a black-box dynamical system (DS) and comparing prediction residuals of two DSs. Despite the empirical success of this dynamical approach, a theoretical understanding of why it works, how well it scales as a function of the token sequence, and when it transfers across embedding models remains lacking. We address these questions by formalizing the classification task as a binary hypothesis test between two stochastic linear DSs. We show that the total variation distance between the stationary marginal distributions of the two DSs can be arbitrarily small even when the dynamics differ substantially, which provides a fundamental accuracy floor for any classifier that ignores token dynamics. We then show that the misclassification probability of DS-based classification decays exponentially in the sequence length $L$, with the decay governed by a dynamical discriminability quantity $\delta^2$ that captures the spectral distance between the two DSs. We also characterize cross-embedding generalization by introducing an approximate intertwining condition between embedding models and establishing a lower bound on the transferable discriminability in terms of the intertwining map's smallest singular value. Together, these results explain the empirical performance of DS-based classification and motivate further investigation into using DS theory to analyze AI systems, in contrast to the more common approach of using AI to model dynamical systems.
