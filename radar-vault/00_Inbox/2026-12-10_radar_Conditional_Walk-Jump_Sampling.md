---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14017
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Conditional Walk-Jump Sampling: Predictor-Free Guidance for Antibody Design

> Nguồn: https://arxiv.org/abs/2612.14017 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14017v1 Announce Type: new 
Abstract: Controllable generation in discrete sequence spaces remains a significant challenge, particularly when navigating sparse, high-dimensional manifolds without the computational overhead of external classifiers. While continuous diffusion models successfully employ predictor-free guidance to steer generation, adapting this steering mechanism to discrete, non-autoregressive frameworks presents distinct modeling challenges. We introduce Conditional Walk-Jump Sampling (cWJS), a method that adapts predictor-free guidance to the discrete domain by incorporating context into both the Langevin "walk" and the denoising "jump" of discrete Walk-Jump Sampling. cWJS uses a joint conditional and unconditional score function, allowing it to steer the sampling trajectory toward user-specified contexts -- defined by categorical or numerical properties -- without relying on external predictors. We validate this approach on antibody design, conditioning on V-gene context classes and joint contexts defined by V-gene assignment, J-gene assignment, and CDR3 length. We demonstrate that cWJS can be trained on 86 million sequences and evaluate controllability on selected contexts from repertoires containing thousands of distinct context classes. Empirically, we find that in local data regimes, increasing the guidance weight $w$ can improve sample diversity and fidelity to the target class, with increases in nearest-training-sequence distance in selected experiments. When conditioned on SARS-CoV-2 binding-enriched V-gene pairs, cWJS generates more candidates within five sequence edits of known binders than when conditioned on binding-depleted pairs, demonstrating steerable exploration of discrete sequence landscapes.
