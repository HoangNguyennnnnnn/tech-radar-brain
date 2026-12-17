---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23756
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# SurgForge: A Multi-Physics Simulation and Synthetic Data Platform for Surgical Robot Learning

> Nguồn: https://arxiv.org/abs/2612.23756 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23756v1 Announce Type: new 
Abstract: Autonomous surgical robotics has made signifi- cant progress in both ex vivo and in vivo settings. However, real-world surgical interaction data, particularly synchronized robot states, actions, and visual observations, remain scarce. Simulation is therefore essential for scalable data generation, policy development, and systematic evaluation. Yet, existing platforms are often tied to specific physics solvers or ren- derings, limiting their extensibility across robotic systems and learning workflows. To address these challenges, we present SurgForge, a GPU-accelerated simulation platform for surgical robot learning that integrates simulation and synthetic-data generation within an extensible infrastructure built on the Newton physics engine. Unlike task-specific surgical simulators, SurgForge provides a unified platform that integrates multiple physics solvers to support diverse surgical robotic systems and deformable tissue models. SurgForge supports both interactive simulation and large-scale parallel rollouts, while decoupling visual rendering from physics to enable diverse, annotated datasets to be generated from reusable interaction trajectories. SurgForge currently provides over 20 tasks, primarily developed for the commercial Sentire Surgical System (C1000) developed by Cornerstone Robotics (CSR), with additional support for the open-source da Vinci Research Kit (dVRK). Together, these capabilities provide a common foundation for simulation, data generation, and policy development. Experiments demon- strate support for reinforcement learning, imitation learning, and agentic research like code-as-polices, alongside sim-to-real transfer of visuomotor policies.
