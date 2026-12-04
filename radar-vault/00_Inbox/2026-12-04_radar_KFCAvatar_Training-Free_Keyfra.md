---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03219
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# KFCAvatar: Training-Free Keyframe Control for Talking Avatar Generation

> Nguồn: https://arxiv.org/abs/2612.03219 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03219v1 Announce Type: new 
Abstract: Audio-driven co-speech avatar generation has achieved impressive visual quality, yet existing methods lack frame-level spatiotemporal control over body motion. In particular, text instructions cannot precisely specify fine-grained poses or align them with exact timestamps. To address this limitation, we introduce KFCAvatar, a training-free framework that enables timestamped keyframe control for existing audio-driven avatar models. Given a reference image and sparse keyframes, KFCAvatar first constructs a dense pseudo-video motion prior through pose interpolation and pose-conditioned video generation. It then employs Keyframe-Anchored Directional Sampling, which locally steers the model's denoising direction toward the prior around each target timestamp. This mechanism improves keyframe fidelity and temporal alignment while preserving smooth transitions, visual quality, and audio synchronization. This modular design allows KFCAvatar to combine different motion priors with existing avatar backbones without retraining. Experiments on a dedicated benchmark demonstrate that KFCAvatar substantially improves the keyframe controllability of existing audio-driven avatar models while maintaining high visual quality and accurate lip synchronization.
