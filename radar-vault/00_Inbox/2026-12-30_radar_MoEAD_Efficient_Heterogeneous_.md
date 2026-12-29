---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43201
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# MoEAD: Efficient Heterogeneous Behavior Mixture-of-Experts for Real-Time End-to-End Diffusion Driving

> Nguồn: https://arxiv.org/abs/2612.43201 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43201v1 Announce Type: new 
Abstract: The computational and memory demands of billion-parameter vision-language-action (VLA) foundation models create a growing efficiency gap for real-time autonomous driving. We investigate how architectural specialization and shared computation can improve planning performance without scaling model size. We propose MoEAD, an efficient heterogeneous mixture-of-experts framework for end-to-end diffusion driving. With only 12.56M trainable parameters atop a frozen ResNet-34 backbone, MoEAD combines a shared diffusion base with four behavior-specific experts through per-trajectory Top-2 routing, generating diverse trajectory candidates in a single two-step denoising pass. To address gradient imbalance and directional conflicts during multi-branch training, we introduce AnchorGrad, an asymmetric gradient coordinator that imposes relative norm bounds and a primary-centered trust region. We establish a theoretical lower bound on primary-gradient alignment before optimizer preconditioning, with no additional inference cost. On 12,146 NAVSIM navtest scenes, MoEAD achieves a mean Predictive Driver Model Score of 89.98 across three inference-noise seeds, reaching a peak of 90.04 without online reinforcement learning. On an NVIDIA RTX PRO 6000 at batch size one, MoEAD achieves 39.2 FPS in eager FP32 with 322 MB of peak GPU memory and 110.4 FPS with FP32 CUDA Graph replay. Expanding the candidate pool from 20 to 100 adds only 1.0 ms for MoEAD versus 23.0 ms for repeated DiffusionDrive sampling with the same ranker in eager FP32. Compared with WAM-Diff at its default reduced precision on the same GPU, MoEAD in eager FP32 achieves a 167-fold inference speedup and uses 82 times less peak GPU memory. These results demonstrate the potential of architectural specialization and computation sharing for efficient autonomous driving. Code and model weights will be available at https://github.com/COOWAI/MoEAD.
