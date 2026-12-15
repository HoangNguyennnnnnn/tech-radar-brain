---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17913
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Tensorized Anytime Coverage Planning for Dubins Vehicles

> Nguồn: https://arxiv.org/abs/2612.17913 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17913v1 Announce Type: new 
Abstract: Coverage planning for curvature-constrained vehicles requires finding collision-free trajectories that cover target regions under motion constraints. This is computationally challenging because coverage often requires long trajectories, while curvature constraints restrict feasible motion connections. To address this challenge, this paper proposes a GPU-accelerated anytime coverage planner for a Dubins vehicle. The method employs a coverage-state tree with tensorized Dubins and coverage evaluation, enabling efficient multilayer expansion to rapidly find feasible trajectories. Batched joint refinement combines multi-interval replacement and cross-branch reconnection to progressively improve trajectory quality. In partially known environments, the planner supports online replanning by retaining valid search information as new obstacles are discovered. Simulation results demonstrate that the proposed planner finds feasible coverage trajectories up to 428.1 times faster than the fastest corresponding baselines, while reducing the trajectory length required to achieve 99% coverage by 52.1% and 32.3% in the concave and warehouse environments, respectively.
