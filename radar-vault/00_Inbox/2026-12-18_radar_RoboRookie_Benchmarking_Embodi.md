---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26252
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# RoboRookie: Benchmarking Embodied Manipulation in Realistic Hidden-State Search Tasks

> Nguồn: https://arxiv.org/abs/2612.26252 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26252v1 Announce Type: new 
Abstract: Most robotic manipulation benchmarks evaluate short-horizon execution on tidy tabletops where targets are fully visible, target counts are known, and the simulator automatically terminates upon physical success. Real domestic manipulation rarely offers such guarantees: after pulling two soup cans from a box of packing foam, a robot has no external signal telling it whether a third remains buried underneath. We introduce RoboRookie, a photorealistic dual-arm tabletop manipulation benchmark for generalist multimodal agents. It centers on hidden-state search with unknown target cardinality (K greater than or equal to 0, including target-free K = 0 episodes) and autonomous stopping. RoboRookie spans five domestic occlusion scenarios covering articulated containers, everyday clutter, loose packing material, self-occluded surfaces, and tool use. All tasks share a task-agnostic prompt and a unified 6-DoF control interface, requiring agents to autonomously interleave active observation, low-level bimanual manipulation, and episode termination. We evaluate models across three evaluation tracks: vision-only (RGB), visible-surface depth projection (RGB-D), and ground-truth 3D poses with exact target counts (Oracle), disentangling 3D grounding, active verification, and low-level control bottlenecks. Evaluating multiple frontier multimodal models reveals sharp capability cliffs across our benchmark. In RGB, half of the models fail on all target-present episodes, while even the most capable models struggle with active underside inspection and sustained tool manipulation. Moreover, confirming target absence under unknown K imposes substantial verification overhead even on successful runs.
