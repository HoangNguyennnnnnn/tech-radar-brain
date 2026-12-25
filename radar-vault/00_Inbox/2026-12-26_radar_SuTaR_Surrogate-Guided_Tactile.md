---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40558
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# SuTaR: Surrogate-Guided Tactile Residual Learning for Vision-Language-Action Models

> Nguồn: https://arxiv.org/abs/2612.40558 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40558v1 Announce Type: new 
Abstract: Adapting pretrained vision-language-action (VLA) models to contact-rich manipulation with limited tactile demonstrations remains challenging. Action-level supervision provides only indirect guidance on how tactile features should modify the policy's predictions. We introduce Surrogate-Guided Tactile Residual Learning (SuTaR), a post-training method that constructs explicit supervision for tactile residuals. SuTaR reuses a frozen pretrained tactile encoder and integrates its features through lightweight adapters that add contact-conditioned residuals to intermediate action-expert features. During training, a response surrogate predicts how candidate residual modifications change the policy's flow-velocity prediction and guides a search for modifications that reduce prediction error. The current policy verifies the selected candidates, and only residuals from candidates that reduce the error become supervision targets for the adapters. The surrogate is used only during training; deployment runs the adapted policy directly. Across six UniVTAC simulation tasks, SuTaR achieves mean success rates of 72.0% with GR00T and 69.0% with SmolVLA, improving over the corresponding baselines by 24.7 and 41.8 percentage points, respectively. Across three real-robot tasks, SuTaR achieves 62.7% mean success, compared with 49.3% for tactile residual adaptation trained without surrogate guidance and 26.7% for GR00T.
