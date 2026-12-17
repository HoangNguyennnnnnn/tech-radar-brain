---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23239
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# SoloSpec: Turning Any LLM into Its Own Diffusion Drafter

> Nguồn: https://arxiv.org/abs/2612.23239 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23239v1 Announce Type: new 
Abstract: We show that a frozen autoregressive (AR) model can serve as its own speculative drafter. SoloSpec trains only a LoRA on the attention layers: with it on, the model drafts a block bidirectionally in one forward pass; with it off, the same weights verify the block causally, preserving the output distribution. It needs no separate draft model, no extra KV cache (reuses from verifier), and adds up to 19x fewer parameters than released external drafters. SoloSpec introduces (1) a prediction carry that seeds each draft with the verifier's distributions on rejected tokens, (2) a new training objective that maximizes the expected accepted length, (3) LiteTree, a learned head that re-scores draft candidates for tree verification, (4) lossy drafting (lower precision, fewer experts, sparse attention) under exact verification, and (5) a one-pass variant that verifies one block while drafting the next in a single forward pass. Across seven dense, MoE, hybrid, looped, and diffusion-trained targets and three GPUs, it accepts 1.3-2.3x as many tokens per verification as the fastest released drafter and, at batch size one, is up to 3.7x as fast as AR and 1.5x as fast as DFlash.
