---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32584
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Beyond the Residual Stream: Concept Steering through Recurrent States

> Nguồn: https://arxiv.org/abs/2612.32584 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32584v1 Announce Type: new 
Abstract: Activation steering typically adds a vector to the residual stream. Hybrid language models carry a matrix-valued recurrent state, which persists across tokens and is read out by the current query. We study this state as a steering site, an approach we call Hybrid Steering (HyS), and compare it with Contrastive Activation Addition (CAA) in the residual stream. Steering matrices, obtained as mean state differences between contrasting texts, are low-rank. A single additive write fades as the model reads further context, so we introduce a clamp: a delta-rule write that holds the state's projection on the leading key directions fixed at every token. HyS combines up to five concepts without subset-specific retuning and better preserves their individual effects than CAA. It is more selective than CAA as well: when the answer language is changed, it rewrites the prose but leaves generated code intact. Recurrent states are therefore a natural site for controlling hybrid models, with more adaptive and composable behaviour than residual steering.
