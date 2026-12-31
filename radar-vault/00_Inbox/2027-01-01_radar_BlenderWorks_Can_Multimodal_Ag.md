---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43824
published: "2026-12-31T00:00:00.000Z"
signal: hf 5
---

# BlenderWorks: Can Multimodal Agents Do Real Work in Blender?

> Nguồn: https://arxiv.org/abs/2612.43824 · 📅 2026-12-31T00:00:00.000Z

👍 5 (Hugging Face Daily Papers) · code: https://github.com/nopnor/BlenderWorks — Multimodal coding agents can already generate plausible 3D assets and scenes in Blender, but whether they can handle real production work remains unclear. A working 3D project is far more than a convincing render: favorable camera angles can hide geometric errors, non-rigid motion, or unintended edits to intact components. We introduce BlenderWorks, a benchmark grounded in real engineering practice for end-to-end 3D work in Blender. Comprising 67 tasks curated from measured drawings, technical manuals, and patents, it spans three core workflows: from-scratch construction (Build), procedural and driven animation (Animate), and scene diagnosis and repair (Revise). To verify open-ended scenes with exact 3D precision, we propose a two-stage Bind-then-Probe protocol: a Bind stage maps custom-named objects and hierarchies to semantic parts; a Probe stage then runs 505 executable checks on 3D geometry, kinematics, baseline preservation, and orthographic form. Benchmarking 8 frontier models shows that GPT-6.2 Sol leads at 81.4%, followed by GPT-6.1 Sol (79.6%) and Kimi K3.1 Pro (71.5%). However, even the strongest models solve fewer than half of the tasks completely (49.3%), struggling with cross-view 3D coherence, rigid-body motion, and non-destructive editing. By separating plausible visuals from working deliverables, BlenderWorks offers a diagnostic testbed for reliable 3D engineering.
