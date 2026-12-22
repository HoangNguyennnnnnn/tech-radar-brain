---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30433
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# VQ-LLMTS: Vector Quantization-based Large Language Models for Time Series Forecasting and Understanding

> Nguồn: https://arxiv.org/abs/2612.30433 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30433v1 Announce Type: new 
Abstract: Integrating continuous time series with a discrete language-model vocabulary requires a representation that supports both numerical patterns and textual context. We propose VQ-LLMTS, which learns hierarchical temporal codes through residual vector quantization and adds them to an LLM's input and output vocabulary. A hybrid synthetic generator trains the temporal codebooks, followed by joint next-token alignment on synthetic tasks and real-world univariate series. The generative model produces text and temporal tokens through a shared head; a separately adapted regression variant provides numerical forecasts. Evaluation distinguishes history-only, history-predicted text, and target-derived oracle text. On M4, the regression variant achieves weighted OWA 0.8685 without future text and 0.8485 with PatchTST-predicted L2 context, although gains vary across datasets and the added TOTEM baseline remains stronger overall. The model also leads five held-out synthetic understanding metrics and achieves the lowest context-conditioned RCRPS among the compared CiK methods. Reconstruction, continuous-latent, and text-perturbation studies support the complete temporal-vocabulary framework without isolating RVQ's incremental downstream contribution.
