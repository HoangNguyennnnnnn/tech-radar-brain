---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.03051
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# CUDA MPC: A GPU-Native Solver for Model Predictive Control

> Nguồn: https://arxiv.org/abs/2608.03051 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2608.03051v2 Announce Type: replace 
Abstract: Model Predictive Control (MPC) delivers constraint-aware control, but its reliance on online optimization limits its use on robotic systems with fast dynamics, high-dimensional models, or long horizons. Existing GPU implementations typically treat the device as a linear-algebra accelerator, incurring repeated kernel launches and high-latency memory transfers. This paper introduces CUDAMPC, a GPU-native MPC framework that co-designs the optimization algorithm, execution model, and memory architecture for CUDA hardware. CUDAMPC pairs a parallel-in-horizon alternating direction method of multipliers (ADMM) splitting with a single fused CUDA kernel, retaining optimization variables in on-chip shared memory and synchronizing adjacent horizon blocks through point-to-point (P2P) communication. These design choices yield speedups of 2.7-10x over compiled implementations of the same algorithm. Across six nonlinear robotics benchmarks, CUDAMPC achieves speedups of 12.3-17.9x over the fastest competing CPU or GPU solver on four benchmarks at N = 1000, with comparable closed-loop accuracy. It enables real-time prediction horizons up to 24x longer than the best CPU solver and is the only evaluated solver to achieve collision-free centralized control of a ten-agent swarm in real time.
