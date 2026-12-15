---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18343
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# RISC-3D: Reconstructing Interactive 3D Scenes from Real-World Captures

> Nguồn: https://arxiv.org/abs/2612.18343 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18343v1 Announce Type: new 
Abstract: 3D Gaussian Splatting (3DGS) enables photorealistic reconstruction of real-world spaces, making it a promising environment for training robot policies in their deployment settings. However, a 3DGS scene is a single static field with no separable objects, collision geometry, or articulated joints; it can be rendered, but not simulated. We present RISC-3D, a framework that converts a metric-scale, multi-room 3DGS reconstruction into an interactive simulation scene. Its core principle is that an object's physical role determines how it is reconstructed and placed back into the scene. An agentic parser segments object instances and assigns each a rigid, articulated, or built-in role. Rigid objects are generatively completed and anisotropically rescaled to their measured extents. Articulated objects are rebuilt part by part at their measured size, preserving joint anchors and motion ranges, while built-in cabinetry is reconstructed in place on its host wall. A support-aware contact stage then resolves interpenetration and floating between objects, and the final scenes are exported to MJCF and USD. On 7 captured multi-room scenes, RISC-3D recovers 83% of annotated objects with a mean translation error of 5.29 cm, while 98.1% of reconstructed objects rest stably under gravity in simulation. Similar performance holds on 10 public InteriorGS scenes, with 4.34 cm translation error and 98.3% stability. Manipulation policies fine-tuned in three RISC-3D scenes transfer zero-shot to a real robot with 60% average success.
