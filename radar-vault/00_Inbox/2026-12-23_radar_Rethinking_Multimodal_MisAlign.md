---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31376
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Rethinking Multimodal (Mis)Alignment for Vision-Language Representation Learning

> Nguồn: https://arxiv.org/abs/2612.31376 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31376v1 Announce Type: new 
Abstract: Vision-language models (VLMs) commonly learn by aligning image and text representations, achieving strong performance on zero-shot classification and image-text retrieval. However, this paradigm is sensitive to imperfect image-text correspondence and can overlook information that is complementary rather than shared across modalities. We investigate whether multimodal representation learning can provide a more robust alternative, while retaining strong cross-modal representations. Recently, CoMM was proposed as a general multimodal framework that explicitly models different types of interactions across modalities: unique, redundant, and synergistic. For the first time, we systematically assess CoMM as a vision-language representation learner, studying its behavior across image-text alignment quality and pretraining scale. We find that CoMM is substantially more robust to misaligned pretraining pairs than alignment-based objectives such as CLIP, while learning strong visual and multimodal representations. At larger scale, however, CoMM lags behind CLIP on standard cross-modal tasks, revealing a trade-off between robustness to misalignment and efficient learning of explicit image-text alignment. To bridge this gap, we introduce CoMM-VL, which augments CoMM's multimodal objective with an explicit image-text alignment loss within the same fused representation space. CoMM-VL substantially improves zero-shot classification and image-text retrieval over CoMM and outperforms established alignment-based VLMs, including CLIP and SigLIP, while largely preserving CoMM's robustness to misaligned data and strong multimodal representations. Across small- and large-scale vision-language datasets, these results show that explicit cross-modal alignment and multimodal interaction can be complementary rather than competing objectives. Code and pretrained weights will be open-sourced.
