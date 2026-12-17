---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25920
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Generative vs. Embedding-Based Emotion Recognition in Dialogue: The Role of Symbolic Multimodal Cues

> Nguồn: https://arxiv.org/abs/2612.25920 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25920v1 Announce Type: new 
Abstract: Emotion recognition in conversation (ERC) requires inferring affect that is often implicit, context-dependent, and unevenly distributed across classes. Large language model (LLM) approaches enrich transcripts with history, emotion interpretations, and retrieved demonstrations, but it remains unclear whether voice and face still help once text is enriched. We study this question on IEMOCAP and MELD under two formulations. In the generative setting, we add verbalised facial Action Units and prosodic descriptors to a strong LLM pipeline and test focal loss. In the discriminative setting, we propose ProCL, a parameter-efficient Prototype-guided Contrastive Learning framework combining Qwen3-Embedding-8B, low-rank adaptation, a class-balanced memory bank, supervised contrastive learning, and multiple HDBSCAN prototypes per emotion. Experiments show that context is the dominant signal and that multimodal gains depend on the formulation: visual cues help IEMOCAP generation most, whereas audio cues are more reliable for ProCL. ProCL achieves 70.98 accuracy and 70.85 weighted F1 on IEMOCAP, outperforming five discriminative baselines while training only 15M parameters, 17.2% of the 87.29M used by the generative reference. Code is available at https://anonymous.4open.science/r/procl-erc-212E/.
