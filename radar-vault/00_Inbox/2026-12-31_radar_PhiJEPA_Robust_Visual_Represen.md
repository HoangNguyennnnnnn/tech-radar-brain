---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.27516
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# PhiJEPA: Robust Visual Representations for World Models via Denoising Latent Predictions

> Nguồn: https://arxiv.org/abs/2611.27516 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2611.27516v2 Announce Type: replace 
Abstract: Can a predictor trained to infer hidden image regions still help a world model plan when part of an object disappears from view and the visible context is blurred? To address this question, we introduce PhiJEPA, a noise-robust joint-embedding predictive architecture that adapts PhiNet's two-stage prediction mechanism to masked Transformers. Specifically, PhiJEPA employs a Transformer-based predictor to predict hidden tokens of an independently corrupted teacher view from sparse, photometrically corrupted context. A token-wise MLP then maps these predictions to clean teacher tokens. Through controlled ablations, we demonstrate that the combined objective improves dense representations over the tested one-stage alternatives. Pre-trained on ImageNet-1K, PhiJEPA outperforms I-JEPA and DSeq-JEPA on dense prediction tasks while achieving competitive classification performance, with 25\% fewer training FLOPs than I-JEPA. Moreover, PhiJEPA scales to ViT-L and ViT-H with a deeper predictor, reaching the highest VOC mIoU among the evaluated ViT-L and ViT-H checkpoints, including iBOT ViT-L, with less training compute. Finally, we integrate the frozen PhiJEPA encoder into DINO-WM and evaluate its planning performance on PushT and OGBench-Cube, where PhiJEPA is competitive with state-of-the-art vision foundation models on clean observations and plans best under moderate blur on PushT. Importantly, we further demonstrate that leveraging the pre-trained PhiJEPA predictor at inference time improves planning performance under partial occlusion and blurred observations. The Python code is available at https://github.com/oist/PhiJEPA
