---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12606
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Bridging the Near-Field Blind Spot: Phase-Selective Geometric Guidance for Dexterous VLAs

> Nguồn: https://arxiv.org/abs/2612.12606 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12606v1 Announce Type: new 
Abstract: Fine-grained dexterous manipulation with Vision-Language-Action (VLA) policies requires precise near-field perception, but wrist RGB is scale-ambiguous and suffers end-effector occlusion. We hypothesize that wrist-mounted direct Time-of-Flight (dToF) sensing can bridge this near-field geometric gap via metric depth, and that its control utility is not uniform but phase-dependent, contributing more during close-range interactions than free-space motion. Accordingly, we build a wrist-dToF VLA framework around a self-occlusion-aware Geometric Utility Gate for phase-selective geometric guidance, coordinating both online depth fusion and training-time future supervision. For fusion, we inject depth into the Action Expert via a gated, zero-initialized cross-attention residual, preserving the pretrained Vision-Language Model (VLM) interface. For supervision, a training-only Generation Expert predicts depth after the executed action prefix under a gate-weighted loss, grounding actions in their geometric consequences. We learn the gate in two steps: offline self-masked pretraining initializes a proximity prior, while joint policy training refines it toward phase-dependent geometric utility. In preliminary real-world three-block stacking, our method raises success from 25.0% (RGB-only $\pi_{0.5}$) to 80.0%, outperforming current-only fusion (55.0%) and uniform future supervision (65.0%). Trajectory analysis reveals higher gate activation during grasping and placement than idle and transport, consistent with our hypothesis. Stage 2 will add ungated ablations, evaluate slot insertion and container opening-retrieval, and test generalization to unseen object sizes and table heights.
