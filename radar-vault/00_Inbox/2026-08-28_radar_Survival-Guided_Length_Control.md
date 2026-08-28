---
type: rss-capture
created: 2026-08-28
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.26374
published: "Fri, 28 Aug 2026 00:00:00 -0400"
---

# Survival-Guided Length Control for Efficient Diffusion Language Models

> Nguồn: https://arxiv.org/abs/2608.26374 · 📅 Fri, 28 Aug 2026 00:00:00 -0400

arXiv:2608.26374v1 Announce Type: new 
Abstract: Diffusion language models (DLMs) generate text by iteratively denoising masked sequences, but standard decoding either fixes the sequence length or relies on ad hoc stopping rules, often leading to unnecessary denoising steps. We recast length selection as a discrete-time survival problem over the end-of-sequence token and propose a plug-in, training-free length predictor that can be added to any existing DLM. Across reasoning and code-generation benchmarks, survival-guided length decoding speeds up inference by up to 7 times while preserving task accuracy. We further find that predicted lengths vary widely even within the same dataset, making model performance sensitive to the chosen length.
