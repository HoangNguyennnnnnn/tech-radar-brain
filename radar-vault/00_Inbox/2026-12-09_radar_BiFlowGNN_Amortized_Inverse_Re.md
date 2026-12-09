---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2509.22207
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# BiFlowGNN: Amortized Inverse Reasoning for Dissipative Fluid Dynamics

> Nguồn: https://arxiv.org/abs/2509.22207 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2509.22207v2 Announce Type: replace 
Abstract: Dissipative fluid dynamics are intrinsically irreversible: fine-scale structures and kinetic energy are progressively lost during forward evolution, making backward state inference fundamentally ill-posed. Multiple distinct past states may evolve into similar future configurations, while long-horizon inverse optimization is often numerically unstable, computationally expensive, and prone to converging to overly dissipated or physically implausible solutions. In this work, we introduce BiFlowGNN, a unified graph-based simulator for efficient forward simulation and backward predecessor inference. Rather than treating backward inference as exact physical time reversal or solving a new optimization problem for each target state, BiFlowGNN amortizes inverse reasoning with a novel shared-parameter bidirectional graph simulator that produces plausible predecessors consistent with the learned forward dynamics. The model uses chunk-symmetric prediction to infer multiple future or predecessor states in a single pass, reducing autoregressive evaluations, and employs algebraically invertible bidirectional message passing at the latent representation level to support computation in both temporal directions. Joint forward and backward supervision adapts the shared parameters to dissipative particle dynamics, without assuming that the underlying physical process is invertible. We evaluate BiFlowGNN on three particle-based fluid benchmarks: Water-3D, WaterRamps, and WaterDrop. Experiments show that BiFlowGNN achieves higher forward rollout accuracy, more reliable long-horizon predecessor inference, and better predecessor compatibility than separately trained graph-based simulators, while using substantially fewer parameters and achieving three times faster inference. Compared with optimization-based inverse solvers, BiFlowGNN accelerates backward inference by over two orders of magnitude.
