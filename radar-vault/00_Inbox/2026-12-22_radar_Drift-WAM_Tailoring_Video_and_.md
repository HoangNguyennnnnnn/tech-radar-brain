---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29867
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Drift-WAM: Tailoring Video and Action Objectives for One-Step World-Action Models

> Nguồn: https://arxiv.org/abs/2612.29867 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29867v1 Announce Type: new 
Abstract: We introduce Drift-WAM, a method for training one-step world-action models (WAMs) without a pretrained multi-step teacher. Recent efficient WAMs compute video features in a single pass, but iterative action sampling still dominates latency, and sampling actions in one step lowers the success rate on RoboTwin 2.0 from 93.1% to 68.9%. We address this drop by tailoring each branch's objective to its role in one-step control. For the video branch, we find that action prediction depends on how much of the future its single-pass features capture rather than on the quality of the generated video, and propose Future Video Alignment (FVA), which aligns these features with those computed from the ground-truth future. For the action branch, a drifting loss applied separately to each action component samples from a multimodal action distribution in one step. Drift-WAM outperforms prior one-step WAMs on RoboTwin 2.0, LIBERO, and LIBERO-Plus and achieves the highest average success rate across four real-robot tasks, reaching 92.6% on RoboTwin 2.0 at 45.5 ms per action chunk, 3.9x faster than its ten-step base model.
