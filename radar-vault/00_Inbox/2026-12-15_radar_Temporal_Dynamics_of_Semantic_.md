---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17946
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Temporal Dynamics of Semantic Lenia: From Autoregressive Senescence in Large Language Models to Certified Positive-Entropy Invariant Subsystems

> Nguồn: https://arxiv.org/abs/2612.17946 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17946v1 Announce Type: new 
Abstract: During long-horizon LLM text generation with growing key-value (KV) contexts, decoding dynamics often degrade into repetition. Inspired by Lenia, Semantic Lenia steers logits via closed-loop unimodal feedback combining target attraction with an upper repulsive ceiling. We study its dynamics in three stages. First, in single-prompt runs up to 800 tokens on Llama-3.1-8B (FP16) and Llama-3.1-70B (4-bit NF4), normalized terminal attention entropy declined in 70B while both models showed intermittent Fisher sensitivity drops (autoregressive senescence). Repulsive ceilings delayed long-window 4-gram repetition by 3.0x-5.5x and lowered common-horizon median statistical inertia in 3/6 seed-42 comparisons, whereas excess repulsion caused alternation and late repeats persisted. Second, on a 3-role autonomous field decoupled from KV-cache growth, interval arithmetic certifies a chaotic horseshoe (topological entropy >= ln 2), whereas removing repulsion forces fixed-point convergence. Under fixed-context BF16 recurrence (16 seeds, two tasks), repulsion raised field perturbation growth and upper-tail twin separation without significantly raising late-mean separation; an exact real-valued coupled model certifies a compact forward-invariant subsystem with topological entropy >= ln 2. Third, a one-step heuristic reproduces the upward shift of required coupling strength in 70B and points to intermediate-layer residual control.
