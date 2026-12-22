---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31470
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Do We Need Target Networks in Deep Q-Learning? (Comparing targetless DQN with classical DDQN)

> Nguồn: https://arxiv.org/abs/2612.31470 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31470v1 Announce Type: new 
Abstract: We analyze the role of a target network in finding an optimal policy in Deep Q-Learning, an important Deep Reinforcement Learning (DeepRL) algorithm. It is generally regarded as a key component of a successful implementation. We mathematically compare the performance of the DQL with and without a target network in various learning scenarios. We do this by presenting a finite-time analysis for online DQL. We calculate the rate at which the two policies, with and without a target network, diverge. We show that the rate is governed by the average Euclidean distance between the state-actions explored by the two versions. We also found that dropping the target network after some initial training does not affect the quality of the policy found. Surprisingly, we found that dropping the target network reduces training variance, boosting numerical stability in the later training stages. A target network is used by Double Deep Q-Learning (DDQL), a popular variant of DQL, to mitigate the overestimation (of the Q-function) problem. We show that this mitigation is only transient, and they both have identical asymptotic performance. To summarize, our analyses suggest that a target network only contributes to numerical stability, not towards finding an optimal policy or in mitigating the overestimation problem.
