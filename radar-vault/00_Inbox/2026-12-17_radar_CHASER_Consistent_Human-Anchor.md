---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23448
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# CHASER: Consistent Human-Anchored Metric Reconstruction of People, Scene and Camera with Motion Priors

> Nguồn: https://arxiv.org/abs/2612.23448 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23448v1 Announce Type: new 
Abstract: Jointly reconstructing human motion, scene geometry, and camera trajectories from monocular video in a common metric world frame remains challenging. Despite recent progress, existing methods struggle to simultaneously achieve accurate, metric-scale human-scene reconstruction, plausible motion, and faithful image alignment. The scarcity of jointly annotated human-scene data further motivates effective exploitation of complementary geometric, human, and motion priors. We therefore present CHASER, a two-stage framework designed to preserve the strengths of these priors while leveraging their complementary information to overcome their individual limitations. First, we introduce a human-prompted scene reconstruction module that conditions a frozen scene reconstruction backbone on pretrained human features to improve human-scene relative placement; we further leverage estimated human bodies as metric references to recover scene scale through robust, training-free fitting, avoiding learned scale prediction from limited training data. Second, we incorporate a generative motion prior trained on large-scale motion capture data to recover plausible world-space motion. Finally, a learned fusion mechanism combines generated motion with image-aligned observations, while scene-aware guidance encourages physically plausible human-scene interactions. Our framework recovers humans, scene, and camera in a unified metric world frame, producing a consistent reconstruction that is accurate, temporally plausible, and aligned with the input video. Extensive experiments demonstrate substantial improvements in human motion reconstruction and metric scene accuracy over existing approaches.
