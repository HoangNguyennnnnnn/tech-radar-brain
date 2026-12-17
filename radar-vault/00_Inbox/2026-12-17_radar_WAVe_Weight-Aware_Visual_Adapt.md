---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23630
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# WAVe: Weight-Aware Visual Adaptation for Vision-Language Models

> Nguồn: https://arxiv.org/abs/2612.23630 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23630v1 Announce Type: new 
Abstract: Large-scale vision-language models have demonstrated strong cross-modal representation capabilities through large-scale image-text pre-training, yet effectively adapting them to downstream scenarios remains challenging. Existing methods mainly adapt either the feature space through prompt learning or the parameter space through parameter-efficient fine-tuning, leaving feature-to-parameter interaction insufficiently explored. Recent feature-conditioned methods bridge the two spaces, but their homogeneous adaptation assumption overlooks structural heterogeneity across Transformer layers and weight types. In this paper, we empirically identify these heterogeneous behaviors in visually induced parameter updates and formulate vision-language adaptation as a structure-aware parameter modulation problem. We propose WaMod, a visually conditioned weight-aware modulation framework that directly transforms visual representations into structured low-rank updates for the text encoder. To accommodate layer-dependent modulation strengths and weight-type-dependent update directions, we design a weight-aware modulator with a low-rank parameterization jointly indexed by layer and weight type, enabling flexible and fine-grained modulation while keeping the pre-trained backbone weights frozen. Extensive experiments across diverse vision-language benchmarks demonstrate that WaMod achieves a 5.08% relative improvement in overall harmonic mean over the average of the compared methods under base-to-novel generalization, while exhibiting strong generalization across datasets and domain shifts.
