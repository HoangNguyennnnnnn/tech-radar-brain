---
type: rss-capture
created: 2026-11-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.33919
published: "Thu, 26 Nov 2026 00:00:00 -0500"
---

# DiCALM: Converting Autoregressive Convolution-Attention Language Models into Discrete Diffusion Language Models

> Nguồn: https://arxiv.org/abs/2611.33919 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

arXiv:2611.33919v1 Announce Type: new 
Abstract: Existing methods for adapting autoregressive (AR) language models to diffusion generation focus mainly on full-attention architectures. More efficient hybrid architectures remain underexplored. We introduce DiCALM, a recipe for converting the hybrid convolution-attention models of the LFM2 family (LFM2 and LFM2.5) from AR to masked-diffusion generation. DiCALM progressively extends LFM2's causal gated convolution so that it captures local context in both directions. It combines this extension with a masking warm-up and joint AR--diffusion training. In controlled experiments, DiCALM performs comparably to the corresponding fine-tuned LFM2.5-based AR models and delivers consistent speedups over them at both the 350M and 1.2B scales: over 1.4x on average and up to 1.79x.
