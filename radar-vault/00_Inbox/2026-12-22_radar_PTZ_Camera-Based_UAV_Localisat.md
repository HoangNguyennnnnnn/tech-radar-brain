---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30378
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# PTZ Camera-Based UAV Localisation Using Pretrained Siamese Visual Networks and Geometric Modelling

> Nguồn: https://arxiv.org/abs/2612.30378 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30378v1 Announce Type: new 
Abstract: Accurate 3D localisation of custom UAVs in GPS-denied environments is critical for applications such as indoor inspection and infrastructure maintenance. While deep learning-based visual methods are robust in unstructured scenes, most rely on object detectors trained on large labelled datasets, limiting their applicability to custom-built UAV platforms. This paper proposes an active PTZ camera-based localisation pipeline that employs a pretrained Siamese visual network as a generic target maintenance front-end, eliminating the need for UAV-specific training data. To address the challenges introduced by dynamic pan-tilt-zoom motion, we introduce a PTZ-aware template update module that adapts the visual template to viewpoint and scale changes, improving target observability over time. Furthermore, we model the UAV as a cylinder and fuse distance estimates from its observed width and height using a particle filter, achieving improved 3D localisation accuracy over width-only approaches. Real-world experiments demonstrate robust target maintenance across different UAV appearances and achieve a 3D localisation RMSE of 0.638 m in an unstructured environment. The system enables cost-effective deployment of fixed ground-based PTZ cameras for automated UAV monitoring and inspection in GPS-denied industrial settings without specialised motion capture infrastructure or UAV-specific training.
