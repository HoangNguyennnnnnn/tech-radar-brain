---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05173
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Online Planning for Continuous Robust POMDPs with Formal Guarantees

> Nguồn: https://arxiv.org/abs/2612.05173 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05173v1 Announce Type: new 
Abstract: Partially Observable Markov Decision Processes (POMDPs) traditionally assume perfectly known transition and observation models, an assumption frequently violated in real-world applications. While Robust POMDPs mitigate this by optimizing against worst-case models, current solvers are strictly limited to offline, finite, and discrete domains. In this work, we present the first practical online planner for continuous-space Robust POMDPs with theoretical guarantees. Our framework systematically reduces the intractable continuous Robust POMDP into a computationally solvable problem through three bounded transitions. First, we formalize the Robust Belief MDP to establish equivalence with the original Robust POMDP. Second, we replace intractable belief transition uncertainties with a dual-optimizable, ball-based uncertainty set. Third, we introduce the Robust Particle-Belief MDP, utilizing a nominal particle belief transition model to bypass the theoretical Bayesian update. We provide rigorous suboptimality bounds at every stage of this reduction. By combining these theoretical bounds with an online Robust MDP algorithm we develop, we deliver the first online Robust POMDP planner for continuous state and observation spaces with formal guarantees.
