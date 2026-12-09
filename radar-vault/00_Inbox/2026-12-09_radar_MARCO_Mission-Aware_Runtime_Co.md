---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12560
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# MARCO: Mission-Aware Runtime Conflict Resolution for Task-Dependent Multi-Robot Systems

> Nguồn: https://arxiv.org/abs/2612.12560 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12560v1 Announce Type: new 
Abstract: Multi-robot systems executing task-dependent missions in constrained environments frequently encounter motion conflicts at shared resources such as aisles, intersections, and doorways. While existing online conflict-resolution methods rely on local priorities or path-level costs, they often overlook the mission-level impact of delays propagated through task dependencies. Conversely, online task-motion replanning is computationally expensive. This article presents MARCO, a mission-aware conflict-resolution framework that evaluates alternative resolutions according to their effect on the remaining mission makespan. MARCO combines an offline chain-based branch-and-bound assignment (Chain-BnB) with an online conflict-resolution method, Multi-branch Disjunctive Graph Search (MDGS). MDGS models candidate actions, including waiting, rerouting, and coordinated multi-robot clearance maneuvers, as branches of an execution graph that captures both robot motion and remaining task dependencies. It then selects the action with the smallest predicted makespan. Under an event-triggered execution scheme, committed decisions remain free of collisions and circular waits despite execution delays. Simulation results show that MARCO consistently completes all tested missions and reduces makespan by up to 11.0% compared with representative local decision rules. Experiments in AI2-THOR and on physical robots further demonstrate the practicality of the proposed framework. Mission-aware conflict resolution thus can substantially improve mission efficiency without the computational cost of repeated task-motion replanning.
