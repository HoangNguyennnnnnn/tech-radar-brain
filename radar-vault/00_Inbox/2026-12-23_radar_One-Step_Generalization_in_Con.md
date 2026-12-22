---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31842
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# One-Step Generalization in Continuous Flows for Categorical Data

> Nguồn: https://arxiv.org/abs/2612.31842 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31842v1 Announce Type: new 
Abstract: Flow matching regresses a velocity field onto a finite training set, and the minimizer of that objective transports noise exactly onto the training points. Trained models nonetheless generalize, and prior work has attributed this gap to three sources: the stochastic training target, the sampling dynamics, and the model. These explanations were developed on images, which lie near a low-dimensional, locally connected manifold. Flow matching has only recently been shown to be effective on categorical data such as text and protein sequences, which under a one-hot embedding lies on a finite set of isolated points, and it is unclear whether and why it generalizes there. We study this question on discrete supports such as permutations and bracket languages, analyzing flow matching along several key axes. We derive the optimal denoiser in closed form and show that the flow map it induces is a lookup table, sending every noise sample to one of the training points. A network regressed onto this optimal flow map still produces novel, valid samples in a single step, without integrating an ODE, so neither the stochastic target nor the sampler accounts for its generalization. Finally, at matched architecture and compute, we show that flow matching stops memorizing at up to 10x less data than masked diffusion and 100x less than autoregression.
