---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02971
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Words to Masks: Pixel Grounding by Reading Out Pretrained MLLM Representations

> Nguồn: https://arxiv.org/abs/2612.02971 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02971v1 Announce Type: new 
Abstract: Pixel-level grounding enables multimodal large language models (MLLMs) to translate visual understanding into precise interactions for AI assistants and embodied agents. However, existing methods rely on costly specialist segmenters or segmentation-specific adaptations, increasing computation and risking degradation of general vision-language capabilities. Our key insight is that pretrained multimodal representations already contain substantial segmentation-relevant information, and the main challenge is accessing it effectively. We introduce Words to Masks (W2M), a lightweight interface where native visual features retrieve target cues from contextualized text states via spatially adaptive cross-attention, without external segmenters, dedicated SEG embeddings, or attention modifications. Remarkably, training only the decoder with a frozen MLLM achieves 70\% cIoU on referring segmentation, rising to 80\% with full adaptation. Controlled experiments confirm that text-state guidance outperforms SEG-state conditioning, while decoding from native visual features better preserves general vision-language capabilities. Across tasks, W2M matches or surpasses specialist-assisted methods with 83\% fewer added parameters and 87\% lower inference latency than a representative SAM-based baseline, highlighting the potential of pretrained representation readout for accurate, efficient segmentation. All code and model weights will be released to public.
