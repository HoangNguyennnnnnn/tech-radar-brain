---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31905
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# DRDF-Det: A Mixture-of-Experts Architecture for Aerial Object Detection

> Nguồn: https://arxiv.org/abs/2612.31905 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31905v1 Announce Type: new 
Abstract: Object scale and density vary across aerial images and within individual scenes, so recognizing different objects requires different amounts of spatial context. Repeated downsampling expands the receptive field but can erase the edges needed to localize small objects precisely. We present DRDFDet, a new mixture-of-experts (MoE) architecture for small object detection in aerial images. Its experts share a convolutional chain and produce features at different depths. Our detail-gated routing module (DG-MoE) selects and mixes two experts at each location. At the finest detection level, the same routing weights control the contribution of P2 detail, which fuzzy memberships for local contrast and semantic support modulate at each location. Mixed aggregation preserves shallow features, and a cross-scale fusion neck combines feature differences measured before and after routing. DRDF-Det achieves 34.90% and 46.41% mAP50 on the VisDrone and AI-TOD validation sets, respectively, exceeding the YOLO-Master-N baseline by 5.18 and 7.81 percentage points.
