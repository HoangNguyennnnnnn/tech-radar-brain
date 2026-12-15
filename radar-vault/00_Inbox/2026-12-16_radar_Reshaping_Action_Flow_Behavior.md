---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19798
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Reshaping Action Flow: Behavior Correction for Flow-Matching Vision-Language-Action Policies

> Nguồn: https://arxiv.org/abs/2612.19798 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19798v1 Announce Type: new 
Abstract: Vision-language-action (VLA) models have shown remarkable capability across diverse manipulation tasks. After deployment, however, a pretrained policy may encounter situations unseen during training, such as an unexpected obstacle that requires a change in its usual behavior. Existing approaches either intervene at inference time, leaving the policy unchanged, or fine-tune it on new demonstrations, which can disrupt its original capabilities. In this paper, we propose a localized behavior correction framework for flow-matching VLA policies. Given correction demonstrations, our framework learns the desired correction through a guided velocity target while preserving the policy's original competence through retain-subspace gradient projection. We further adapt the preservation strength across the correction trajectory, applying stronger protection to frames that demand larger corrections and are more likely to interfere with the original capabilities. Experiments on robot manipulation demonstrate that our method corrects deployed policies while preserving their original competence, with adaptive preservation further improving retention.
