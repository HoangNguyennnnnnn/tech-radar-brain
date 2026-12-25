---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38386
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# Transductive Generative Modeling: Learning Robot Policies that can Extend to Unseen Conditions

> Nguồn: https://arxiv.org/abs/2612.38386 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38386v1 Announce Type: new 
Abstract: Conditional generative modeling enables learning multimodal robotic behaviors from demonstrations, while robust generalization to unseen conditions outside the training distribution remains a challenge. In this work, we propose Transductive Generative Modeling (TGM), an algorithm that leverages a transductive reparameterization of conditional generative models for Out-of-Support (OOS) generalization. This reparameterization allows some OOS conditions, which we call delta-representable, to be represented by an in-support anchor and an in-support displacement. Rather than applying transduction directly to policy outputs, TGM applies a learned bilinear correction to the anchor-conditioned denoising function or velocity field in diffusion and flow matching models, respectively. We develop a multi-output bilinear parameterization with shared latent features, characterize its expressivity, and provide a Taylor interpretation that motivates the parameterization and reveals its underlying structural assumptions. We further adapt TGM to contact-rich manipulation through future-state prediction and learned inverse dynamics, and to visual observations through task-relevant keypoint representations. We instantiate TGM across multiple robotics tasks in simulation and in hardware, including navigation and manipulation, and evaluate its performance on different unseen conditions. Across all tasks, TGM outperforms existing methods and demonstrates more robust generalization under unseen conditions.
