---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23873
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# NERVE: Noise-Variability-Robust EEG Foundation Model with Soft Electrode-Cortical Interactions

> Nguồn: https://arxiv.org/abs/2612.23873 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23873v1 Announce Type: new 
Abstract: Electroencephalography (EEG) is central to brain-computer interfaces (BCIs) and many clinical applications, measuring electrical brain activity. Recently, EEG foundation models have gained attention as task-agnostic, universal representation learners, addressing heterogeneity across tasks and datasets. However, prior work largely focuses on handling signals with diverse formats and often overlooks signal acquisition challenges, including low signal-to-noise ratios (SNR), high variability across samples, and spatial dependencies arising from electrode placement and latent cortical interactions, which can degrade generalization in real-world setting. To address these challenges, we propose NERVE, a novel noise-variability-robust EEG foundation model with soft electrode-cortical interactions. Specifically, a noise-robust neural tokenizer is trained through temporal-spectral reconstruction from noise-augmented inputs, learning discrete EEG tokens that are resilient to noise with high-level semantic information. Then, NERVE is pre-trained to predict the neural codes of masked EEG patches, integrated with a variability-robust objective that promotes uniform EEG representations. To capture acquisition-induced electrode-cortical spatial dependencies, we introduce an electrode-cortical-routing transformer that models electrode interactions through latent cortical groups. NERVE achieves competitive performance across diverse BCI tasks, improves robustness to noise and variability, and shows measurable gains on a real-world consumer-grade EEG benchmark compared with existing EEG foundation models.
