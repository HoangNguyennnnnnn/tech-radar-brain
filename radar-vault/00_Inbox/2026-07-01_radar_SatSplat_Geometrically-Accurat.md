---
type: rss-capture
created: 2026-07-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.28581
published: "Tue, 30 Jun 2026 00:00:00 -0400"
---

# SatSplat: Geometrically-Accurate Gaussian Splatting for Satellite Imagery

> Nguồn: https://arxiv.org/abs/2606.28581 · 📅 Tue, 30 Jun 2026 00:00:00 -0400

arXiv:2606.28581v1 Announce Type: new 
Abstract: High-resolution satellite imagery demands 3D reconstruction methods that deliver both speed and geometric accuracy. Recent adaptations of 3D Gaussian Splatting (3DGS) to satellite imagery demonstrate strong efficiency, but reconstruction quality often degrades under diverse illumination across multi-date, high-altitude acquisitions (with small intersection angles), limiting applicability to remote sensing and vision tasks. We present SatSplat, the first framework to adapt 2D Gaussian Splatting (2DGS) to satellite photogrammetry, with online camera adjustment. We approximate satellite cameras with an affine model and learn a minimal delta parameterization for in-splat camera refinement from dense observations. The formulation is implemented with a 2DGS scene representation. To handle time-varying shadows and illumination changes, we integrate geometric shadow mapping and per-camera color correction during training. Across the evaluated DFC2019 and IARPA2016 benchmark sites, SatSplat achieves strong geometric accuracy while significantly outperforming prior 3DGS-based baselines. On our processed DFC2019 benchmark, SatSplat reduces mean absolute error by 11.93% and peak video memory by 31% relative to the previous state of the art. Our approach enables large-scale digital surface modeling with practical computational efficiency. The project page is available at https://gdaosu.github.io/satsplat/.
