---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03216
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model

> Nguồn: https://arxiv.org/abs/2612.03216 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03216v1 Announce Type: new 
Abstract: Pretrained Vision-Language Models (VLMs) have demonstrated remarkable capabilities in visual understanding, yet extending these established foundations to image generation within Unified Multimodal Models (UMMs) remains challenging. Rather than relying on independent diffusion backbones or auxiliary VAE representations, we introduce Beers, an end-to-end UMM that directly preserves the native visual encoder and language backbone of a pretrained VLM, fully sharing multimodal computation across understanding, generation, and editing. To address the challenges of direct RGB prediction, we introduce a Dimension Bottleneck into the gated detail-residual pathway and append three Transformer blocks in the pixel prediction head. Furthermore, we construct a progressive training paradigm by incorporating Masked Image Reconstruction during pretraining and continuously co-training on instruction-based editing, which mitigates task conflicts, enables a smooth transfer from understanding to generation, and unlocks zero-shot generalization to multi-turn image editing. Extensive experiments demonstrate that Beers achieves state-of-the-art generation performance among UMMs of comparable scale while nearly fully preserving the VLM's understanding capabilities.
