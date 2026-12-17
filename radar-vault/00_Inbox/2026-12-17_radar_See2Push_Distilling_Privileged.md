---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23528
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# See2Push: Distilling Privileged Policies into Point-Cloud Policies for Non-Prehensile Loco-Manipulation

> Nguồn: https://arxiv.org/abs/2612.23528 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23528v1 Announce Type: new 
Abstract: Goal-directed object rearrangement through non-prehensile loco-manipulation requires learning effective contact interactions across objects with diverse geometries. While existing state-based policies have demonstrated promising performance in this task, they require reliable object state estimation during deployment. To address these challenges, we present See2Push, a framework for learning point cloud-based non-prehensile loco-manipulation policies for a quadrupedal mobile manipulator using onboard sensing. We first train a privileged teacher policy through reinforcement learning using a contact-reset strategy that combines proximal and broad resets through performance-based sampling to improve sample efficiency. We then distill the teacher policy into an egocentric, point cloud-based student policy operating on depth observations from onboard cameras. The student receives supervision from both the teacher's predicted actions and latent object representation. We evaluate See2Push in simulation using a Boston Dynamics Spot equipped with an arm across ten objects with distinct geometries, spanning rigid, wheeled, and articulated swivel categories. Our simulation results demonstrate that the proposed contact-reset strategy improves sample efficiency during teacher training across all three object categories compared with other exploration baselines. Furthermore, incorporating supervision from the teacher's latent object representation improves the student's success rate by 13.5% over action-only distillation, averaged across object categories under position and yaw tolerances of 5 cm and $5^\circ$, respectively.
