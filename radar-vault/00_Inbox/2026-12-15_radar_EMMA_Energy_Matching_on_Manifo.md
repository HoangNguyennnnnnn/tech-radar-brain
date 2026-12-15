---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17680
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# EMMA: Energy Matching on Manifolds through Ambient Perturbations

> Nguồn: https://arxiv.org/abs/2612.17680 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17680v1 Announce Type: new 
Abstract: Contemporary learned priors for inverse imaging problems are typically defined implicitly through denoisers or score networks. In this work we propose a more explicit approach coined \textbf{E}nergy \textbf{M}atching on \textbf{M}anifolds through \textbf{A}mbient perturbations (EMMA); a simple method for learning an explicit energy-based prior $p(x) \propto \exp(-\mathcal{E}_\theta(x))$ with $\mathcal{E}_\theta: \mathbb{R}^d \to \mathbb{R}$. The energy is trained to admit small values on the training data and to grow governed by a convex target profile when moving away from the data. The resulting objective resembles gradient-free score matching. We show that the training problem admits a closed-form solution, which converges to score matching in a certain limit for fully supported data as well as data living on a lower dimensional submanifold. Because $\mathcal{E}_\theta$ is an explicit energy, it can be used directly in variational reconstruction or sampling based inference and, in particular, allows for Metropolis Hastings correction contrary to methods learning only a score. We provide numerical experiments on toy examples as well as high-dimensional imaging problems (denoising, accelerated MRI).
