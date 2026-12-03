---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02961
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# ExRaGS: Explaining Radar Observations with Gaussian Splatting for Scene Reconstruction and Synthesis

> Nguồn: https://arxiv.org/abs/2612.02961 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02961v1 Announce Type: new 
Abstract: Scene reconstruction and novel view synthesis enable realistic sensor simulation for autonomous driving, where radar is particularly valuable for its robustness in adverse weather. However, building a reusable radar scene representation is challenging because raw measurements entangle static scene geometry with imaging effects, including motion distortion and structured artifacts. We introduce ExRaGS, an end-to-end Gaussian splatting framework that explains radar observations through a unified forward model of direct-return formation and structured artifact generation. Our differentiable beamwise Gaussian rasterizer accounts for intra-scan motion and FMCW range shifts, allowing a shared scene geometry to explain direct returns across varying acquisition conditions. Within each beam, we model receiver saturation and repeated echoes from the same projected Gaussians via artifact propensities, linking artifact patterns to persistent scene sources rather than absorbing them into the underlying geometry. On Boreas and Oxford Radar RobotCar, ExRaGS achieves state-of-the-art performance in both held-out view synthesis and geometric reconstruction, and improves PSNR by $2.17$ and $2.28\,\text{dB}$ over RadarSplat, respectively, when revisiting scenes without further optimization. Evaluations on our real-world recordings further validate consistent scene-level map reuse across distinct trajectories and driving speeds.
