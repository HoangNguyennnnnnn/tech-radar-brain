---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31838
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# R2-PolGS: High-Fidelity Polarimetric Splatting via Roughness-Guided Illumination and Residual-Progressive Densification

> Nguồn: https://arxiv.org/abs/2612.31838 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31838v1 Announce Type: new 
Abstract: 3D Gaussian Splatting (3DGS) has emerged as a powerful paradigm for novel view synthesis. However, recovering accurate shape on reflective surfaces remains challenging due to intricate light-surface interactions and the lack of geometric constraints. While polarimetric imaging provides physical cues for surface normal estimation, existing polarimetric 3DGS methods still face limitations. Their specular illumination model relies on idealized assumptions that ignore surface roughness, and their densification strategy fails to capture high-frequency details effectively. To overcome these limitations, we propose R2-PolGS, a polarimetric Gaussian splatting framework for high-fidelity reflective surface reconstruction. Specifically, we develop a Roughness-Guided Level-of-Detail Illumination (R-LOD) model that leverages mipmap environment maps to dynamically sample different LOD based on learned per-surfel roughness, thereby achieving appearance factorization. Furthermore, we introduce a polarized RPM Surfel densification strategy that incorporates Residual-driven densification, Progressive gradient thresholding, and Multi-level polarimetric guidance, enabling adaptive recovery of micro-geometry details. Extensive experiments on synthetic and real-world datasets demonstrate that our method achieves state-of-the-art rendering quality and notably narrows the geometric gap to implicit polarization reconstruction methods on reflective surfaces, in about 10 minutes of training.
