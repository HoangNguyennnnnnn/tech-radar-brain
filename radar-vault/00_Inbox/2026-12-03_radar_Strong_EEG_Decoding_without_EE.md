---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03068
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Strong EEG Decoding without EEG-Specific Pretraining: A Simple Reversible Interface for Vision Backbones

> Nguồn: https://arxiv.org/abs/2612.03068 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03068v1 Announce Type: new 
Abstract: EEG foundation models have shown strong transfer performance, but the added value of EEG-specific pretraining relative to readily available cross-modal pretrained models remains insufficiently characterized. We ask whether a structured visual expression of EEG can enable strong decoding without EEG-specific pretraining. We introduce exactly invertible phase-interleaved temporal folding, a parameter-free interface that rearranges a channel-time EEG segment into a two-dimensional tensor without discarding samples. Temporal morphology becomes visible as local amplitude contrasts and repeated bands, with an explicit mapping from visual neighborhoods to temporal offsets. Across 12 downstream benchmarks, ImageNet- and DINOv3-initialized EfficientNet-B0, ConvNeXt-Tiny, and ViT-Small models provide a strong full-fine-tuning baseline without EEG-specific pretraining. The same ConvNeXt-Tiny architecture, fine-tuned separately for each task, exceeds the strongest available published EEG foundation-model reference on both primary metrics for 8 of 12 datasets. Matched random-initialization and layout controls show that both visual initialization and sample ordering at fixed input shape contribute to the result. These results establish vision pretraining with a reversible EEG interface as a strong cross-modal baseline for full-fine-tuning EEG decoding.
