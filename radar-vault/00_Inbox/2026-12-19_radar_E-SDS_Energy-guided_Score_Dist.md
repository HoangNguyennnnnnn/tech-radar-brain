---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27926
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# E-SDS: Energy-guided Score Distillation Sampling for Realistic Text-to-3D Synthesis

> Nguồn: https://arxiv.org/abs/2612.27926 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27926v1 Announce Type: new 
Abstract: Score Distillation Sampling (SDS) transfers pretrained 2D diffusion priors to text-to-3D generation but often produces over-smoothed, view-inconsistent geometry. We propose Energy-Guided SDS (E-SDS), which adds a viewpoint-aligned energy critic learned within the pretrained VAE of a latent diffusion model. For each rendered viewpoint, the critic uses diffusion references conditioned on matched view descriptors, mitigating the front-view bias of text-to-image priors. We fine-tune only the VAE decoder and define a multi-scale Perceptual Alignment Energy (PAE) that aligns encoder and decoder activations without external supervision. On DreamFusion gallery and Objaverse prompts, E-SDS improves CLIP similarity and FID over state-of-the-art methods; user studies confirm improved perceived 3D coherence and photorealism.
