---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28056
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Better Than a Perfect Match? When Soft-DTW Divergences Reward Distortion

> Nguồn: https://arxiv.org/abs/2612.28056 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28056v1 Announce Type: new 
Abstract: Soft-DTW divergences were introduced to tolerate temporal misalignment while ensuring that exact matches receive the lowest loss. Here, we show that both the ordinary and sharp divergences can instead reward distorted predictions under the standard squared Euclidean cost. Using simple, strictly increasing signals with only ten time points each, we demonstrate two distinct failures: an exact match can be a strict local minimum yet be outperformed by a different signal, or it can be a saddle point where arbitrarily small distortions reduce both losses. We further generalize these constructions to longer sequences. Among finite, symmetric, nonnegative ground costs vanishing at equality, we show that no nonzero temperature-independent smooth cost on the real line guarantees ordinary divergence nonnegativity across all temperatures, whereas a temperature-matched logarithmic correction restores this guarantee. For the sharp divergence, even at a fixed temperature, every nonzero length-independent cost in this class fails on sufficiently long signals. In model classes admitting certain shared linear readout updates from an exact fit, minimizing expected alignment loss prevents vanishing reconstruction error even with noiseless labels. Exploratory neural network experiments show that reconstruction accuracy can deteriorate as training loss continues to decrease.
