---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19535
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Learning Lagrangians as Transferable Material Primitives for Manipulating Flexible Objects

> Nguồn: https://arxiv.org/abs/2612.19535 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19535v1 Announce Type: new 
Abstract: Manipulating a flexible object requires accurate models of its dynamics, especially for quick motion. Typical maneuvers of the object, such as moving a payload or making contact with the environment, result in these dynamics being qualitatively different from movement in open space, yet learned models usually treat the object and its configuration as a single system to be learned, hampering generalization. Instead of confounding the physics in this way, we propose learning a material primitive: a pointwise, continuous learned model of the flexible material inside a Lagrangian formulation. This primitive is independent of the evaluated domain, reducing changes in the configuration to constraints on the degrees of freedom without requiring retraining. We demonstrate this behavior in simulation on a steel strip held by a robotic arm, trained on only a single 15 s video, and evaluate predictions and plans of the strip's motion without feedback. Compared with existing residual-correction methods on rod models, we achieve half the error on motions and boundary conditions beyond the training data, at similar time cost. Preliminary experiments on real video of a vibrating ruler suggest the improvement in transfer extends beyond simulation.
