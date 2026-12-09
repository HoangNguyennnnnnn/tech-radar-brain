---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2602.02841
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Semantics-Aware Generative Latent Data Augmentation for Zero-shot Speech Emotion Recognition

> Nguồn: https://arxiv.org/abs/2602.02841 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2602.02841v3 Announce Type: replace 
Abstract: Despite recent advances in speech foundation models (SFMs), speech emotion recognition (SER) still struggles in low-resource languages where labeled emotional speech is scarce. SFMs provide strong general-purpose representations, but downstream fine-tuning remains vulnerable to data scarcity. To address this, we propose a semantics-aware generative latent data augmentation (GeLDA) framework that leverages conditional diffusion models to synthesize samples in an SFM-induced latent space. Because this space is low-dimensional and concentrates task-relevant information compared to the input space, GeLDA enables efficient, high-quality data generation. GeLDA conditions generation on auxiliary feature vectors that capture semantic relationships among emotion classes and languages, facilitating data augmentation in low-resource languages. We further introduce a challenging and practical zero-shot SER setting in which only neutral-emotion speech samples are available for the target low-resource language. Averaged over five repetitions, GeLDA improves the Whisper-large-based SER baseline by 5.7 percentage points in unweighted average recall, closing 30.2\% of the gap to the Oracle setting. GeLDA also improves few-shot SER with limited and imbalanced target-language data. Code and checkpoints are publicly available: https://github.com/JaesungBae/GeLDA
