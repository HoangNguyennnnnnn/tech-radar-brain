---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25196
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Industrial-Grade Visual Odometry: Tightly Coupled Encoder Fusion in cuVSLAM

> Nguồn: https://arxiv.org/abs/2612.25196 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25196v1 Announce Type: new 
Abstract: Visual odometry provides accurate motion estimates and constrains drift by tracking persistent scene landmarks, but can fail under low texture or visual corruption and lacks direct metric scale in monocular configurations. Wheel encoders provide complementary metric motion constraints that are insensitive to scene appearance and lighting, yet they accumulate drift and are vulnerable to slip. This paper integrates wheel-encoder odometry into cuVSLAM as a tightly coupled factor in both the pose solver and bundle-adjustment backend, with support for differential-drive and Ackermann kinematics. On the 13-segment ADI-AMR stereo benchmark, fusion improves the stereo vision-only baseline from 0.242 m to 0.097 m mean absolute pose error. On the nuScenes mini set, fusion reduces mean absolute pose error from 1.964 m to 0.523 m against a scale-corrected monocular baseline, a factor of 3.8x, and recovers metric scale directly rather than through an oracle alignment. The added constraint preserves real-time tracking, with per-frame runtime remaining below 2 ms. Controlled degradation experiments show that fusion remains bounded during camera blackout by falling back to encoder constraints, while under wheel slip a deviation gate down-weights the corrupted encoder residual, keeping fusion close to vision-only accuracy rather than degrading to the encoder-only failure mode. These results show that tightly coupled encoder factors improve metric robustness without sacrificing visual-odometry efficiency.
