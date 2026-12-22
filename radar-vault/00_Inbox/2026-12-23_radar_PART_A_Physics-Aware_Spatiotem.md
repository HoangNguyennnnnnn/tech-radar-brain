---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31450
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# PART++: A Physics-Aware Spatiotemporal Radar Transformer for Class-Agnostic Moving-Object Detection

> Nguồn: https://arxiv.org/abs/2612.31450 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31450v1 Announce Type: new 
Abstract: Incomplete annotations and sparse radar returns make it difficult to detect rare moving objects and estimate their motion. We present PART++, a spatiotemporal extension of the Physics-Aware Radar Transformer (PART). This fully sparse radar-only model estimates object existence, a representative surface point, and ground-plane velocity across object categories. PART++ initializes object queries from clusters of returns with similar positions and velocities. Doppler consistency and radar cross section (RCS) guide how each query weights returns for velocity estimation and surface localization. Randomly masking annotated boxes and assigning soft existence targets reduce reliance on exhaustive annotations. PART++ calibrates tangential velocity from cluster displacement across sweeps and uses the refined velocities to extrapolate historical query positions for causal attention. With about 1.2 million parameters, PART++ achieves class-agnostic average precision (CA-AP) of 0.8896 on nuScenes with conventional radar and 0.8286 on View-of-Delft (VoD) with four-dimensional (4D) radar. Relative to single-frame PART, PART++ reduces mean average velocity error (mAVE) by 5.7% on nuScenes and by 30.4% on VoD. Quantitative results show robust detection at night, in rain, and under varying degrees of occlusion, while qualitative examples on both datasets show detections of unannotated moving objects. Code and pretrained model weights will be publicly available at https://github.com/sunyinghao-uestc/PART.
