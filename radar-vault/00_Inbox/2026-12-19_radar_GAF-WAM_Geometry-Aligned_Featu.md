---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28387
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# GAF-WAM: Geometry-Aligned Features for Direct Geometric Conditioning within the Action Expert in World Action Models

> Nguồn: https://arxiv.org/abs/2612.28387 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28387v1 Announce Type: new 
Abstract: Robotic manipulation requires precise 3D spatial reasoning, yet world action models (WAMs) built on pretrained video generators operate on appearance-centric representations that are poorly matched to the 3D space in which actions are defined. Geometry naturally bridges this gap, but many existing geometry-aware WAMs primarily introduce geometric information through auxiliary supervision on the video backbone, leaving the action expert to access geometric cues indirectly through visual representations rather than direct geometric conditioning. We propose GAF-WAM, a world action model in which geometry serves as an explicit interface between future prediction and action generation. A frozen VGGT encodes current geometry, while a lightweight Geometry Adapter maps predictive video features to future geometric features; both directly condition the action expert through parallel cross-attention. GAF-WAM achieves average success rates of 99.15% on LIBERO and 92.37% on RoboTwin 2.0, and ablations show that both geometric anchoring and action-driven adaptation contribute. Real-world dual-arm experiments further show effective manipulation as spatial relationships evolve.
