---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23081
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Decoupling Sequence Reading from Target-Selective Latent Recurrence via Asymmetric Two-Sweep Modelin

> Nguồn: https://arxiv.org/abs/2612.23081 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23081v1 Announce Type: new 
Abstract: Standard autoregressive models tie context reading and target computation in one uniform stack, forcing memory/compute to scale symmetrically over long histories and prediction frontiers. Homogeneous looped Transformers relax fixed depth via weight reuse but repeat full-sequence passes and overwrite shared residual workspace. We introduce Asymmetric Two-Sweep Architecture (ATSA), a backbone-agnostic paradigm separating linear-time reading and exclusive prefix maintenance from target-selective latent refinement. Pass 1 processes all N tokens once via a linear-time recurrent encoder, a dense latent sweep over a shared procedure library, and exclusive FP32 prefix memory; Pass 2 gathers only M <
