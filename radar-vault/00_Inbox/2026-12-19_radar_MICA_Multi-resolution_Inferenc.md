---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27995
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# MICA: Multi-resolution Inference via Curvature-adaptive Scheduling and Entropy-aware Attention

> Nguồn: https://arxiv.org/abs/2612.27995 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27995v1 Announce Type: new 
Abstract: Diffusion Transformer (DiT) architectures have demonstrated strong performance in video generation. However, the quadratic complexity of self-attention, coupled with iterative flow matching solvers, imposes prohibitive inference latency. Existing paradigms incur substantial computational redundancy: they perform static full-resolution processing across all layers and follow heuristic noise schedules, failing to exploit the highly non-uniform spatiotemporal information density of the generative ODE. Temporally, trajectory curvature provides an indicator of local integration difficulty. Spatially, layer-wise attention entropy characterizes the concentration of token interactions. Motivated by these observations, we propose \method, a multi-resolution acceleration framework integrating Curvature-Adaptive Scheduling (CAS) and Entropy-Aware Sparse Linear Attention (EA-SLA). CAS uses curvature profiles to guide resolution-stage partitioning and integration-step allocation, while EA-SLA retains dense attention in selected high-entropy layers and applies sparse linear attention to the remaining layers. For 720p generation on a single NVIDIA H20 GPU, \method achieves speedups of up to $12.42\times$ on Wan2.1-14B and $7.53\times$ on LingBot-1.3B, while keeping VBench scores within 1.79 and 0.94 points of dense inference, respectively.
