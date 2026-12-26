---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40610
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Deconstructing Selective Full-Parameter LLM Post-Training:ZeRO-2 State Integrity, Prefix Cost Laws, and When Static Masks Suffice

> Nguồn: https://arxiv.org/abs/2612.40610 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.40610v1 Announce Type: new 
Abstract: Freezing transformer blocks accelerates full-parameter LLM post-training without altering architectures or inference, yet frozen weights can hide optimizer-state corruption and equally wide masks can incur very different backward costs. We deconstruct selective post-training atop stock DeepSpeed ZeRO-2 and vLLM via a controlled harness (FREELUNCH). First, we diagnose a multi-group AdamW recovery bug where frozen weights stay exact while no-decay moments drift; fail-closed flat-partition inversion cuts reactivation error 18,884x (+8.60 GiB peak 14B memory), complementing lighter view repair. Second, 14B profiling (K=25/40) shows backward time drops 42.92 ms per frozen prefix block (R2=0.9993) independent of contiguity, forced input gradients erase 94.0% of the inter-mask gap, and scoring hooks add +457.8 ms/step. Third, across five matched 14B SFT schedules (n=5), one-shot selection saves 18.7% active time, while periodic updates and scoring already cause 98.4% of adaptive selection's runtime tax with swaps disabled. Finally, we largely attribute an equal-wall SFT reversal to unmatched Live-CodeBench fences, cut forked 14B GRPO tail backward time 27.3% (6.25% full step, n.s.) via cooldown, and show RL spikes hijack post-EMA scores (mitigated offline by pre-EMA L1).
