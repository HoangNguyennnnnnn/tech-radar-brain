---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03229
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# SHEMA: Learning to Listen with Temporal-Depth Prefixes for Frozen SpeechLLMs

> Nguồn: https://arxiv.org/abs/2612.03229 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03229v1 Announce Type: new 
Abstract: Existing SpeechLLM adaptation methods primarily focus on improving language model reasoning, while largely overlooking how incoming speech is represented during streaming. We propose SHEMA, a listening-centric framework that steers intermediate speech representations through temporal-depth-conditioned prefixes. A lightweight prefix generator is trained solely with downstream response supervision, keeping both the speech encoder and LLM decoder frozen. Across two SpeechLLM backbones and three tasks, SHEMA consistently outperforms parameter-matched encoder LoRA, while achieving competitive performance with LLM-side LoRA in several settings. Representation analyses reveal multidimensional perturbations that remain distinguishable through the frozen LLM decoder. Inference-time interventions further confirm their functional importance, highlighting the effectiveness of steering how SpeechLLMs listen rather than modifying how they reason.
