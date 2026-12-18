---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27944
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# ATHENA: A Task-agnostic Harness for Embodied Navigation Agents

> Nguồn: https://arxiv.org/abs/2612.27944 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27944v1 Announce Type: new 
Abstract: Frontier VLMs are increasingly capable of decision making for robotics, offering a promising foundation for agentic navigation across tasks such as instruction following, object search, and locating a place shown in a photo. However, prior agentic harnesses often rely on fixed workflows or task-specific modules. We present ATHENA, a minimal task-agnostic harness that equips VLMs with only two types of tools, perception and movement, without task-specific design. The agent decides when to perceive, when to move with tools, and when to act directly with primitive actions. Without extra training, ATHENA outperforms prior agentic harnesses with real movement on six benchmarks across four task families with VLMs of varying capability, reaching 86.0% SR on R2R-CE with GPT-6-Astra. We further deploy ATHENA on a Unitree G1 for real-world multi-room exploration. Our analysis reveals that evaluation configurations alone can shift success rates by 12 points, that perception rather than movement is the main bottleneck for object search, and that additional components such as stop verification or backtracking do not yield consistent gains, supporting a minimal design.
