---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31430
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# UniTra: Learning Unified Transition Representations for Latent World Models

> Nguồn: https://arxiv.org/abs/2612.31430 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31430v1 Announce Type: new 
Abstract: World models commonly learn forward dynamics by predicting future states from current states and actions. Yet the same interaction can also be formulated through inverse dynamics, which infers the action from the initial and resulting states, and backward dynamics, which infers the initial state from the action and resulting state. These formulations capture different environment dynamics underlying the same interaction, raising the question of whether they reveal a shared underlying dynamical structure. To answer this question, we propose UniTra, a transition-centric representation learning framework for latent world models. UniTra represents an interaction as a state transition and learns a unified representation across different dynamical formulations. By combining masked-transition prediction with cross-formulation consistency, UniTra encourages the learned representations to capture the underlying dynamical structure shared across different formulations. The resulting representation supports multiple dynamics readouts, including forward prediction, inverse action inference, and backward state inference. Extensive experiments provide empirical evidence for a shared, learnable dynamical structure across these formulations and demonstrate the effectiveness of UniTra in latent world modeling and goal-conditioned planning. Code will be available on GitHub.
