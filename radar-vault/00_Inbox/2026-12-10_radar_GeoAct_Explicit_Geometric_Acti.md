---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14599
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# GeoAct: Explicit Geometric Action Decoding for Vision-Language-Action Models

> Nguồn: https://arxiv.org/abs/2612.14599 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14599v1 Announce Type: new 
Abstract: Vision-language-action (VLA) models provide an important foundation for generalist robot manipulation. Existing methods typically predict control commands conditioned on visual and language features. Although visual features retain information about changes in target position, the action expert must implicitly learn to translate this information into robot motion. Generated actions can therefore depend on demonstration layouts and struggle to adjust to target position changes during execution. We propose GeoAct, an Explicit Geometric Action Decoding framework that changes the action expert's output representation and decoding to generate motion relative to the interaction target. It consists of two connected modules. Task-related target selection (TTS) selects interaction targets from instructions and observations, providing a reference position for action generation. Geometric action decoding (GAD) defines image-plane motion directions relative to the target, uses the action expert's predictions to determine movement magnitudes, and converts the resulting image displacement and depth change into three-dimensional control commands using camera intrinsics and extrinsics. Thus, the action expert learns motion relative to the target, allowing actions to adjust as its position changes. Extensive experiments across multiple simulation benchmarks and real-world robot tasks demonstrate the superiority of our proposed method, particularly in adapting to changes in object layouts and perturbations to the robot's initial state, while maintaining a lightweight model.
