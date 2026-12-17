---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26459
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Kernel-Guided Optimal Transport for Visual Token Compression in Vision-Language-Action Policies

> Nguồn: https://arxiv.org/abs/2612.26459 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26459v1 Announce Type: new 
Abstract: Vision-language-action policies process long visual sequences each time they predict a new action chunk. Many tokens describe the same surface and add to prediction cost, while a few patches carry distinct cues about the end effector or target. We propose KGOT-VLA, a training-free method that compresses visual tokens at the input to a frozen policy's language backbone. It probes current visual features with time-aligned action queries from the last prediction adopted by the controller. A joint affinity kernel combines visual similarity and query responses to select complementary anchors and guide optimal transport of source features to them. The compressed visual tokens retain anchor positions and use mass-dependent attention biases. We measure prediction latency on an RTX~4090. At 87.5% pruning on LIBERO, KGOT-VLA speeds up prediction by $1.62\times$ for OpenVLA-OFT and $1.20\times$ for $\pi_{0.5}$. Their success rates are 96.55% and 95.75%, compared with 97.00% and 96.90% unpruned. At 75% pruning on RoboTwin 2.0, FlashVLA $\pi_{0.5}$ and DM0.5 achieve $1.47\times$ and $1.41\times$ speedups, with success rates of 88.86% and 92.28%, respectively. On a physical robot, $\pi_{0.5}$ at 75% pruning succeeds in 28 of 30 bottle pick-and-place trials and 25 of 30 BinFill trials, matching its unpruned success rates on both tasks.
