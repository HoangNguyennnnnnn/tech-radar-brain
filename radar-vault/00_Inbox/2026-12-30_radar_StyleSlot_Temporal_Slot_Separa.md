---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41771
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# StyleSlot: Temporal Slot Separation and Scheduled Anti-CFG Distillation for Style Transfer

> Nguồn: https://arxiv.org/abs/2612.41771 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.41771v1 Announce Type: new 
Abstract: Minimax H3 is a 33B-parameter video generation model that can also synthesize still images through lightweight, training-free modifications, distinct from the dedicated Minimax H3-Image release. However, unmodified H3 video models fail to conduct content-preserving style transfer on either video or images. In this report, we present the training method for \textbf{StyleSlot}, an open-source content-preserving image style transfer model built on the 33B Minimax H3 Video FL2VA backbone (trained in September 2026) that also supports multi-subject-driven image generation. We separate content reference, style reference, and target image along the temporal axis of 3D RoPE using frame indices $(0, 48, 24)$, pair asymmetric reference resolution preprocessing with decoupled content/style conditioning, and fine-tune a rank-32 LoRA adapter using a noise-level-aware \emph{Anti-CFG-Distillation} objective anchored to a frozen unconditional teacher across a three-stage Curriculum Continual Learning schedule. We further detail an evaluation protocol combining qualitative comparisons with CSD style similarity, Content Preservation Cut-Off (CPC) scores, Aesthetic scores, and targeted ablations.
