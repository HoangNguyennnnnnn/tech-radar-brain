---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17748
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# NetVLA: Networked Vision-Language-Action Models for Coordinated Multi-Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.17748 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17748v1 Announce Type: new 
Abstract: Coordinated manipulation among independently controlled robots requires shared task understanding and compatible action execution, under partial observations and evolving workspace dynamics. However, independently executed VLA policies lack a shared reasoning basis for consistent team coordination, whereas centralized joint-action policies make local action updates dependent on varying robot-server communication delays. In this paper, we propose NetVLA, a new networked VLA model for temporally and spatially coordinated multi-robot manipulation. The fundamental idea is to centralize team reasoning over a common scene representation on an edge server, while retaining robot-specific action generation in individual robots. We design a persistent 3D scene that fuses partial observations across robots and time, while preserving useful spatial evidence and limiting stale information. We adopt a shared reasoning backbone to produce common coordination information and robot-specific contexts, and develop local 3D action experts to generate individual action chunks. Moreover, we design a three-stage training procedure with complementary losses to align shared reasoning with local action generation and promote task coordination through collaboration-phase supervision. We evaluate NetVLA in RoboFactory involving two to four robots, where results show that NetVLA achieves 80.9% mean success, exceeding pi0.5 by 17.7 percentage points.
