---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27717
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# TICK: Self-Grounding from Unlabeled Videos for Open-World Activity Recognition

> Nguồn: https://arxiv.org/abs/2612.27717 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27717v1 Announce Type: new 
Abstract: Open-world activity recognition requires identifying actions without relying on predefined candidate vocabularies. Although vision-language models (VLMs) can generate unrestricted activity descriptions, their predictions often reflect the broader scene or temporally adjacent events rather than the observed action. We introduce TICK (Telling Instants apart by Contrasting their Kin), a label-free reinforcement learning framework that learns activity recognition from unlabeled videos. TICK contrasts the support for generated hypotheses across moments of the same video. Focusing uses conditional likelihood and Sharpening uses contextual verification, both scored by a frozen copy of the model without external teachers. The resulting policy produces a single free-form prediction without additional inference-time computation. Trained on unlabeled exocentric video, TICK transfers zero-shot to three unseen egocentric datasets across five backbones from three model families (Qwen, GLM and MiMo), enabling a 4B model to outperform frozen models up to 122B. The same recipe also supports zero-shot exocentric-to-exocentric, egocentric-to-egocentric and egocentric-to-exocentric recognition from clean and noisy sources. It does so from both clean, scripted sources (Charades, Charades-Ego) and noisier, in-the-wild sources (ActivityNet, EgoLife), improving three egocentric datasets (EPIC-KITCHENS-100, GTEA Gaze, GTEA Gaze+) and two exocentric datasets (Breakfast, MPII Cooking 2). None of the test datasets contributes training videos or labels. TICK also reduces wrong-moment predictions from 26.6% to 19.0% and transfers to other recognition protocols and temporal-understanding benchmarks, with gains of up to 5.6 points on temporal tasks while preserving general multimodal capabilities. These results show that unlabeled video can teach VLMs to recognize specific actions without a label bank.
