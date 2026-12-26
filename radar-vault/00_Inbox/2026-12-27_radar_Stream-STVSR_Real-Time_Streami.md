---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14373
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Stream-STVSR: Real-Time Streaming Space-Time Video Super-Resolution with Diffusion Models

> Nguồn: https://arxiv.org/abs/2612.14373 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.14373v2 Announce Type: replace-cross 
Abstract: Space-time video super-resolution (STVSR) aims to increase both the spatial resolution and frame rate of videos. Existing diffusion-based methods achieve strong restoration quality, but their high inference cost limits real-time processing of continuous video streams. To address this limitation, we propose Stream-STVSR, to the best of our knowledge, the first diffusion-based framework for real-time streaming STVSR. Stream-STVSR aggregates temporal context through block-causal modeling, restores the input frames at high resolution in a single step, and uses them to guide intermediate frame generation. To exploit spatial priors from image super-resolution models, we introduce rolling reference memory (RRM) and image prior distillation (IPD). RRM enhances selected input frames with an image super-resolution model and keeps the latest reference available to subsequent chunks even after it leaves the history window. IPD transfers spatial priors from an image super-resolution teacher to the video model, improving detail restoration and perceptual quality. Experiments on both synthetic and real-world benchmarks show that Stream-STVSR achieves competitive perceptual quality while delivering 1080p video at 48 FPS in real time, $40.3\times$ faster than existing diffusion-based STVSR methods such as OSDEnhancer. Code and models are available at \href{https://github.com/ATH-MaaS/Stream-STVSR}{\texttt{https://github.com/\allowbreak ATH-MaaS/Stream-STVSR}}.
