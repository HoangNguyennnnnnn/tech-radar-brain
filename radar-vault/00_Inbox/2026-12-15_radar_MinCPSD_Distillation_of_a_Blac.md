---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17933
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# MinCPSD: Distillation of a Black-Box Model into a Thinking Model with Minimal Contrastive On-Policy Self-Distillation

> Nguồn: https://arxiv.org/abs/2612.17933 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17933v1 Announce Type: new 
Abstract: The strongest reasoning models are served as black boxes that expose neither token probabilities nor their chains of thought, so distilling them usually means fine-tuning a student on text it did not generate. For a student that already thinks step by step, off-policy imitation disrupts its reasoning process, whereas on-policy self-distillation (OPSD) conditions on a full solution that lies far from the student's own failed attempt. We propose MinCPSD, which turns the black-box teacher into a trajectory-level diagnostician. Reading a failed student chain, the teacher locates where reasoning derails (the earliest wrong step for a calculation error, or the earliest commitment to a dead-end approach for an approach error) and writes a few sentences of non-spoiling guidance. A frozen copy of the student conditioned on this guidance, calibrated against a same-problem placebo note to strip prompt-induced shifts, serves as the self-teacher on unguided rollouts. On AIME and HMMT problems where Qwen3-4B with thinking fails all four unforced runs, one round raises pass@4 from 2 (via forced answering) to 13 of 41 (6 to 14 for Qwen3-8B), while SFT collapses and full-solution OPSD reaches 5 and 11 of 41; further rounds reach up to 17 and 20 of 41, and MinCPSD leads in three of four LiveCodeBench settings. Code: https://github.com/jimmylihui/MinCPSD
