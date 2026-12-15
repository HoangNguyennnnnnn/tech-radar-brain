---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20025
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# DCTM-RRT: Distributed and Communication-Aware Temporal Memory-Based RRT Exploration for Multi-AGV in Unknown Environments

> Nguồn: https://arxiv.org/abs/2612.20025 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20025v1 Announce Type: new 
Abstract: With the increasing need for multi-robots to explore unknown regions, the integration of efficient collaborative exploration strategies is absolutely essential. One method to address this issue is frontier-based rapidly-exploring random tree (RRT), which has been widely deployed in autonomous ground vehicles (AGVs). However, its greedy tendency to select the highest reward often results in suboptimal exploration. Additionally, it is heavily dependent on a fully connected and centralized system, which lacks robustness in exploring communication-restricted environments. To resolve the aforementioned challenges, we propose a distributed and communication-aware temporal memory-based and rapidly-exploring random tree (DCTM-RRT) exploration strategy for distributed multi-robots in an unknown environment. DCTM-RRT is composed of several components to promote distributed architecture, such as frontier partition, relative pose transformation, and stuck recovery functions. Leveraging the relative pose transformation as the fundamental of exchanging information, each AGV can perform frontier partition to determine optimal unknown zone to explore, reducing overlapping between AGVs. Moreover, the stuck recovery mechanism allows an AGV to continue its exploration even when there are no remaining frontiers in its assigned area, while other AGVs carry on with their exploration. DCTM-RRT has exhibited a significant improvement in exploration time, ranging from 137.19% to 209.61% in both simulated and real-world scenarios (206.62%) when compared to existing exploration techniques. Concurrently, it has demonstrated reduced network usage in data transmission, achieving between 19.12x and 24.93x less data transmission during the same exploration period. The source code for our proposed work is available at https://github.com/hikashi/DCTM-RRT/.
