---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28606
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Graph2Act-VLA: Enhancing Long-Horizon Manipulation with Object-Centric Graph Representations of Stage Goals

> Nguồn: https://arxiv.org/abs/2612.28606 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28606v1 Announce Type: new 
Abstract: Recent Vision-Language-Action (VLA) models have explored intermediate subgoal representations to guide action generation in long-horizon manipulation. However, existing representations face a fundamental trade-off: semantic subtasks provide concise task descriptions but lack explicit object-state and spatial constraints at the subgoal stage, whereas subgoal images capture complete target object configurations but introduce task-irrelevant background information. To address these limitations, we propose Graph2Act-VLA, a VLA model that learns object-centric stage goals to guide coarse-to-fine action generation. Specifically, we represent each stage goal as a Subgoal Object-State Graph, where nodes encode target object positions and edges capture pairwise spatial relations, providing a compact representation of desired object configurations without reconstructing entire target scenes. An Object-Slot Goal Prediction (OSGP) module encodes these structured goals into intermediate tokens for VLA policy conditioning. To translate object-level goals into actionable motion guidance, a Coarse Motion Guidance (CMG) module in the action expert predicts coarse 3D waypoints towards the stage goal, which guide fine-grained action chunk generation. Extensive experiments across seven simulation tasks and four long-horizon real-world tasks demonstrate that Graph2Act-VLA achieves mean manipulation success rates of 62.4% and 73.5%, respectively, outperforming the strongest baselines by 9.7 and 22.5 percentage points. Ablation studies further validate the benefits of structured subgoal representations and coarse-to-fine action generation.
