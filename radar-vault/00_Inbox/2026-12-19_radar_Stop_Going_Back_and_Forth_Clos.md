---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28129
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Stop Going Back and Forth: Closed-Loop Global Spatial Memory for Lifelong Object Navigation

> Nguồn: https://arxiv.org/abs/2612.28129 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28129v1 Announce Type: new 
Abstract: Lifelong object navigation requires embodied agents to solve successive tasks in persistent environments while retaining and reusing knowledge acquired from experience. Existing methods build semantic and geometric memories from egocentric observations, then use VLMs to retrieve targets or select unexplored frontiers. Yet these local memories are fragmented and updated without global reconciliation or feedback from prior actions. Consequently, perceptual errors and short-sighted decisions can repeatedly redirect agents to visited regions, causing Decision Oscillation. We propose LoopNav, a closed-loop global spatial memory framework that integrates global spatial context, recent decisions, and environmental evidence within a unified reasoning state. LoopNav filters noisy observations using semantic, visual, and spatial consistency, integrates trusted memories and frontiers into a global top-down map, and uses recent action history to stabilize VLM planning. Across OGN, OVON, and GOAT-Bench benchmarks, LoopNav achieved the highest success rate, outperforming the strongest baselines by up to 13.5 percentage points while reducing the decision-oscillation failure rate to 7.8%. It further completes 63 of 75 real-world trials, demonstrating its potential for lifelong navigation in physical indoor environments.
