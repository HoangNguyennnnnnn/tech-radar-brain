---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.20104
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Sensorimotor World Models: Perception for Action via Inverse Dynamics

> Nguồn: https://arxiv.org/abs/2606.20104 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2606.20104v2 Announce Type: replace 
Abstract: Perception for action suggests that representations of the world should be shaped not by visual fidelity alone, but by their relevance for actions. At the same time, latent JEPA-style world models advocate learning compact predictive states from high-dimensional observations to facilitate the prediction of future states, but end-to-end training of these models is nontrivial because representations may collapse if our only goal is to construct a latent state that is easy to predict. We introduce a sensorimotor world model (SMWM): a latent world model trained end-to-end with inverse dynamics regularization. This single regularizer addresses both issues: it prevents representation collapse and induces action-aligned representations. By encouraging latent states to preserve information about the action underlying a transition, it biases the model toward the controllable degrees of freedom of the environment while suppressing uncontrollable distractors. This yields stable latent world models trained from offline, reward-free trajectories, without frozen encoders, exponential moving averages, or complex latent regularizers. Empirically, SMWM learns compact, interpretable latent spaces and enables competitive planning performance across simple 2D and 3D control tasks.
