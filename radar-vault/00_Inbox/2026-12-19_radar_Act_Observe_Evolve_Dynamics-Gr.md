---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28265
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Act, Observe, Evolve: Dynamics-Grounded Real2Sim2Real for Adaptive Deformable Manipulation

> Nguồn: https://arxiv.org/abs/2612.28265 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28265v1 Announce Type: new 
Abstract: How can robots learn to manipulate complex deformable objects through scalable physical experimentation? Real-world trials are costly and difficult to reproduce, while simulation requires accurate predictions of object responses to new actions.
Our key insight is that object dynamics connects physical world modeling and manipulation policy learning. We introduce Act, Observe, Evolve (AOE), a dynamics-grounded Real2Sim2Real framework that enables AI agents to conduct physical experiments across both learning processes.
AOE combines structural priors with action-conditioned 4D supervision from real interactions to build reusable simulation assets. Agents test modeling assumptions through recorded action replay and conduct parallel experiments from shared simulation states to refine executable skills and manipulation policies.
Real-world feedback drives the co-evolution of models and policies. Measured object responses guide model refinement, while agents revisit challenging decisions in simulation to improve policies. In turn, policy experiments reveal which physical predictions matter most for subsequent decisions, guiding model calibration.
In simulated rope routing, agents with physical experimentation tools solve 7 or 8 of 8 development layouts after one revision, while those without solve none. Across four real-world manipulation tasks, one round of deployment feedback raises overall success from 69.2% to 84.6%.
