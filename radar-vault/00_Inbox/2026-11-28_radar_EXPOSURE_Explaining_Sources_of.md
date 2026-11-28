---
type: rss-capture
created: 2026-11-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.34248
published: "Fri, 27 Nov 2026 00:00:00 -0500"
---

# EXPOSURE: Explaining Sources of Uncertainty in Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2611.34248 · 📅 Fri, 27 Nov 2026 00:00:00 -0500

arXiv:2611.34248v1 Announce Type: new 
Abstract: Shapley values in reinforcement learning are used to explain which observation features drive an agent's behavior and expected return, but not its certainty. Explaining certainty requires understanding how observation features influence different sources of return uncertainty, and Shapley values need the agent's prediction for every subset of visible features. We propose EXPOSURE, which uses one mask-aware belief network for both action selection and Shapley explanations. It explains the variance of the return, split into an observational part due to missing features and an inherent part due to the environment's own randomness, and the entropy of its belief over the masked features. In tic-tac-toe and Minesweeper, where exact Shapley values are computable, EXPOSURE gives more accurate explanations of expected return and its uncertainty, while uniquely explaining belief uncertainty.
