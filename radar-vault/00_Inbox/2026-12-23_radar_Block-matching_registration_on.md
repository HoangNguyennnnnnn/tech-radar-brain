---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31741
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Block-matching registration on the sphere using polym\"obius transformations

> Nguồn: https://arxiv.org/abs/2612.31741 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31741v1 Announce Type: new 
Abstract: The highly folded cortex of gyrencephalic brains is hard to register in 3D, so spherical registration is commonly used to instead align feature maps such as sulcal depth on a sphere. Most existing methods rely on deformation models that only promote diffeomorphism through soft constraints, do not provide a direct inverse, and limit global alignment to rotations. They lack symmetric formulations, and some are slow or make energy functions hard to swap. Our contribution is twofold. First, we introduce a new deformation model on the sphere, polym\"obius transformations, which are to M\"obius transformations what polyaffine ones are to affine ones in Euclidean space. M\"obius transformations are conformal diffeomorphisms of the sphere, and polym\"obius transformations blend their generators into a stationary velocity field whose exponential is a diffeomorphism by construction, with a simple inverse and support for log-Euclidean operations. Second, we propose a spherical block-matching registration algorithm based on this model. Local matches are found independently on small blocks of the feature maps and used to estimate a M\"obius or a polym\"obius transformation. Our approach has a symmetric formulation and leverages differentiable programming, which makes it fast and modular. We evaluate our method on the alignment of manual annotations after registration, on the recovery of synthetic deformations, and on the regularity of the estimated transformations. It compares favourably with state-of-the-art methods, yielding accurate correspondences without topological folding, while offering a new perspective on spherical registration.
