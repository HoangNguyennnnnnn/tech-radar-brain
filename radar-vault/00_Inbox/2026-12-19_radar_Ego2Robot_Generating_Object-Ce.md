---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28251
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Ego2Robot: Generating Object-Centric Robot Demonstrations from Egocentric Videos with Astra

> Nguồn: https://arxiv.org/abs/2612.28251 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28251v1 Announce Type: new 
Abstract: Converting monocular human videos into robot demonstrations remains fragile: direct hand-retargeting breaks under camera shake, contact occlusion, and human-to-robot morphology mismatch, while full-scene 3D reconstruction fails at millimeter contact tolerances in cluttered environments. Building on the multimodal spatial reasoning and program-synthesis capabilities of GPT 6.3 Astra, we present Ego2Robot, an object-centric real-to-sim replay framework that recovers task outcomes, support surfaces, and contact constraints rather than copying human joint kinematics. Ego2Robot pairs GPT 6.3 Astra object programs with selective MuJoCo simulation strictly for active interacting bodies, while keeping static clutter in a camera-registered photographic layer (retaining 64.77% of observed pixels across 53 tabletop runs). Planned motions generalize across fixed arms, dual manipulators, and a 16-DoF Allegro hand under automated 960 Hz physics verification and source-frame synchronization. Across 64 manipulation trajectories from public human videos, replay cuts median object center error from 11.11% to 4.98% of the image diagonal across 3,005 visible pairs. On two arms fitted with an Allegro hand, opposition-frame fitting lifts motion passes from 13 to 45 of 128 and preload control achieves 10/10 strict free-object grasps. Recentering from initial displacement recovers strict passes from 71 to 130 of 145 paired perturbations (+40.69 pp), at a median 31.13 s local runtime and USD 13.97 total API cost.
