---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03760
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Reward Fine-tuning of One-step Generators via Backward Drifting

> Nguồn: https://arxiv.org/abs/2612.03760 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03760v1 Announce Type: new 
Abstract: Reward fine-tuning of one-step generators remains challenging, since existing alignment methods typically rely on tractable likelihoods or multi-step sampling trajectories, neither of which is available in one-step generators. To overcome this, recent works adopt drifting frameworks, which can be understood as a forward Euler discretization of a Wasserstein gradient flow (WGF) toward the target distribution. However, the forward Euler scheme is sensitive to the regularity of the energy, guaranteeing enegy decrease only for smooth energies with sufficiently small step sizes. In this work, we propose Backward Drifting, a stable post-training method for one-step generators based on the backward Euler discretization of the WGF, i.e., the JKO scheme. The backward scheme decreases the energy at every step for any step size and requires no smoothness of the energy. By formulating each JKO step as an unbalanced optimal transport problem, we derive a regression objective that requires neither adversarial training nor reward gradients. On 2D synthetic data, Backward Drifting converges stably across step sizes even when the forward method diverges. Across various image scales and rewards, Backward Drifting performs competitively with existing reward-gradient-free methods. In particular, it achieves state-of-the-art performance on SANA-Sprint with GenEval as the target reward.
