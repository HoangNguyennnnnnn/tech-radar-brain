---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03104
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# VFOM-GS: Volumetric Fourier Opacity Maps for Relightable Gaussian Smoke Reconstruction

> Nguồn: https://arxiv.org/abs/2612.03104 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03104v1 Announce Type: new 
Abstract: Reconstructing dynamic smoke from rendered multi-view videos requires recovering fine-scale geometry while accounting for self-shadowing. Although volumetric Gaussian reconstruction has advanced view synthesis, approaches focused on camera-side transmittance neglect light-side attenuation, baking shadows into primitive colors and limiting relighting. We present VFOM-GS, a shadow-aware 4D Gaussian reconstruction framework that explicitly couples self-shadow formation to the reconstructed density field. Our Volumetric Fourier Opacity Map (VFOM) encodes analytic Gaussian ray profiles in a compact Fourier basis to estimate light-side transmittance. Additionally, the proposed Per-Pixel Depth Normalization (PDN) fits the encoding interval to each light ray's local depth range, improving effective depth resolution. To enable gradient-based optimization of Gaussian parameters, we make both the light and camera passes of our VFOM-based rendering pipeline differentiable. This pipeline models attenuation separately from color while retaining efficient Gaussian rasterization. Experimental results on several datasets show that VFOM-GS combines efficient real-time rendering with superior quality on dense-view synthetic data and competitive quality on sparse-view real captures. The project will be available at https://xieyouchen.github.io/vfom-gs/
