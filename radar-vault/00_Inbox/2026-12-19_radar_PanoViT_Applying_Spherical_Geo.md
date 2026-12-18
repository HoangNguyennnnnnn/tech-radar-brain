---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27824
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# PanoViT: Applying Spherical Geometry to Vision Transformers for Efficient 360{\deg} Panoramic Understanding

> Nguồn: https://arxiv.org/abs/2612.27824 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27824v1 Announce Type: new 
Abstract: Despite the strong generalizability of vision foundation models, they struggle to achieve comparable performance on panoramic images due to spatial distortion and horizontal boundary discontinuity. Existing methods attempt to mitigate distortion by replacing conventional square patches with tangent patches. However, they retain the original patch locations and strides, resulting in severe oversampling near the poles. This leads to computational redundancy and conflicts with the non-overlapping patch sampling used in Vision Transformers. To address these limitations, we propose PanoViT, which adjusts tangent patch sampling to reduce overlap from 81.5% to 1.3%. We further introduce a 3D RoPE that incorporates continuous spherical geometry into positional encoding while adapting to varying input resolutions. Experiments on panoramic depth estimation and semantic segmentation demonstrate that PanoViT outperforms directly finetuned vision foundation models and achieves competitive performance with state-of-the-art methods. Furthermore, PanoViT reduces the number of patches by 36.1%, significantly improving efficiency. PanoViT can be applied to various ViT architectures, addressing spatial distortion and boundary discontinuity while improving computational efficiency.
