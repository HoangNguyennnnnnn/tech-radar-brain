---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03635
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Learning the Myopic Policy in Restless Bandits with Unknown Markovian Dynamics

> Nguồn: https://arxiv.org/abs/2612.03635 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03635v1 Announce Type: new 
Abstract: We study the restless multi-armed bandit (RMAB) problem, where at each time a player chooses one of K arms, observes its state, and receives a reward, while all arms evolve according to unknown Markovian dynamics. This problem class has been applied to a variety of problems, including spectrum access with time-varying channels, federated learning with client selection over unreliable links, and recommendation systems with evolving user preferences. Solving the RMAB problem is mathematically intractable even when the arm dynamics are known, making it particularly challenging in the unknown dynamics setting. Existing approaches for unknown dynamics typically employ weak regret benchmarks, comparing performance against the best fixed arm selected in hindsight.
 In this work, we move beyond the conventional weak regret framework by establishing a learning framework centered on the myopic policy, a dynamic, belief-dependent strategy. We introduce a regret criterion relative to a myopic genie with full knowledge of the underlying dynamics and develop the Myopic Learning for Restless Bandits (MLRB) algorithm to learn this policy under unknown dynamics and partial observability. The algorithm integrates adaptive exploration, online estimation of Markovian dynamics, and belief-state tracking to enable dynamic arm selection. We establish a finite-time regret bound and show that MLRB achieves logarithmic regret with respect to the myopic genie under appropriate conditions. Simulation results show that MLRB significantly outperforms state-of-the-art methods, validating the effectiveness of our approach.
