---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18077
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# DiffusionPack: Offline Bin Packing with Custom Human Preferences

> Nguồn: https://arxiv.org/abs/2612.18077 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18077v1 Announce Type: new 
Abstract: The three-dimensional bin packing problem (3D-BPP) is fundamental in robotic palletizing and warehouse automation, where systems must generate compact, feasible layouts that also satisfy user-defined requirements. Existing exact and heuristic methods scale poorly or cannot accommodate dynamic preferences, while learning-based approaches typically require retraining for new constraints. We present DiffusionPack, a planning framework that formulates 3D-BPP as a conditional generation problem and learns the joint distribution of complete packing layouts using a diffusion model. To ensure physical feasibility, diffusion outputs are refined through a projection mechanism guided by point-based heuristics. The method incorporates user guidance at inference: hard constraints are enforced through inpainting, and soft preferences are integrated via guidance functions. Natural language instructions are supported through an LLM that translates user input into constraint specifications. {Real-world experiments on a Franka robot demonstrate the feasibility of our approach to practical robotic packing tasks.
