---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27441
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Efficient Conversion of 3D PBR Meshes to a Relightable Triplane-Based 3D Gaussian Splatting Representation for Transmission

> Nguồn: https://arxiv.org/abs/2612.27441 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27441v1 Announce Type: new 
Abstract: We propose a framework for converting physically based rendering (PBR) mesh assets into a relightable triplane-based 3D Gaussian Splatting (3DGS) representation compatible with existing video transmission pipelines. The proposed representation augments triplane-based neural Gaussians with bidirectional reflectance distribution function (BRDF) material attributes, including albedo, roughness, and metallicity, enabling physically based rendering under novel viewpoints and environment lighting. To avoid the costly multi-view, multi-illumination render-and-retrain pipeline used in prior approaches, we introduce a mesh-direct supervision strategy that optimizes triplanes and MLPs directly from mesh geometry and UV-aligned material textures via mesh-intersecting ray supervision. Experimental results show that the proposed method enables high-fidelity conversion of mesh material properties while yielding a more compact representation than existing direct mesh-to-3DGS conversion approaches. The proposed framework provides a practical pathway toward a common representation for synthetic and real-captured 3D assets, enabling efficient composition and transmission.
