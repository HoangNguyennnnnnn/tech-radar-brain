---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23577
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views

> Nguồn: https://arxiv.org/abs/2612.23577 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23577v1 Announce Type: new 
Abstract: 3D Gaussian Splatting (3DGS) has shown potential for 3D reconstruction and novel view synthesis. Feed-forward 3DGS methods avoid costly per-scene optimization. However, obtaining accurate 3DGS in a single forward pass remains challenging when facing dense unposed images. In this paper, we present \textbf{PivotSplat}, a geometrically accurate feed-forward 3DGS method designed for dense-view images. PivotSplat uses a frozen visual foundation model (VFM) as the backbone to predict per-view camera parameters, depth maps, and patch tokens, which are then unprojected into 3D tokens. A training-free, similarity-based 3D token merging strategy then aggregates redundant tokens across dense views, so that the number of Gaussian primitives scales adaptively with scene content. Merged tokens are decoded by a geometry-appearance decoupled Gaussian decoder, which injects geometry tokens into appearance decoding. With shared weights and layer-index embeddings, the decoder further supports flexible adjustment of the number of attention layers at inference time. During training, stochastic solid volume rendering enables accurate depth rendering and thus provides stronger geometric supervision. PivotSplat introduces only 112.6M trainable parameters on top of the frozen VFM and requires 60 GPU-hours for additional training. Extensive experiments on Replica, TUM, and DL3DV show that PivotSplat significantly outperforms state-of-the-art methods in RGB-D view synthesis across various numbers of inputs, while effectively controlling the number of Gaussian primitives and GPU memory consumption.
