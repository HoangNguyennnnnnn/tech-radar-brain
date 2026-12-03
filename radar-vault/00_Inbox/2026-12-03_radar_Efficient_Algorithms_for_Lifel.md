---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02637
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Efficient Algorithms for Lifelong Representation Learning in Linear Bandits Beyond Task Diversity

> Nguồn: https://arxiv.org/abs/2612.02637 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02637v1 Announce Type: new 
Abstract: We study lifelong learning in linear bandits, where a learner faces a sequence of tasks with a shared feature extractor. Many existing algorithms require diversity of tasks to establish meta-regret guarantees, while provable algorithms without requiring task diversity suffer from computational intractability. We establish a black-box reduction from the problem to \textit{online subspace selection}, also known as online principal component analysis: any online subspace selection algorithm with a low competitive ratio can be used as a subroutine of our proposed algorithm, \textit{BRESS}, to achieve low cumulative regret across tasks. As an example, we instantiate this reduction with the results from \cite{warmuth2008randomized} and show that \textit{BRESS} achieves a cumulative regret bound of $\tilde{O}\rbr{Nm \sqrt{\tau}+ N^{\frac{2}{3}} \tau^{\frac{2}{3}} d + Nd^2 +\tau m}$. We demonstrate the computational efficiency empirically on a synthetic dataset.
