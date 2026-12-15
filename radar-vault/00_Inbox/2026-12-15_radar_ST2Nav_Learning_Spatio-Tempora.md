---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18219
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# ST2Nav: Learning Spatio-Temporal Relations for Topological Vision-and-Language Navigation

> Nguồn: https://arxiv.org/abs/2612.18219 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18219v1 Announce Type: new 
Abstract: Online topological maps support long-range planning for vision-and-language navigation in continuous environments. During exploration and backtracking, previously discovered locations may be observed again, causing first-discovery order to differ from last-observation order. Spatial distances and node-wise step encodings do not explicitly distinguish these two aspects of exploration history. The challenge is to transform recorded temporal differences into contextual representations that inform navigation decisions. We propose ST2Nav, a spatio-temporal relation learning framework that couples temporal reasoning with topological planning. During training, Masked Temporal Relation Recovery (MTR) leverages visual-linguistic context to reconstruct discretized first-discovery and last-observation intervals for masked node pairs. Rather than treating timestamps as static lookup indices, MTR produces differentiable soft relation embeddings that are injected into Spatio-Temporal Graph-Aware Self-Attention (ST-GASA) alongside shortest-path spatial biases. This coupling allows task-level navigation gradients to directly regularize temporal relation learning and upstream node representations within a single forward pass. At inference, ST2Nav bypasses the recovery heads and directly queries recorded relations, preserving spatio-temporal reasoning with negligible overhead. Experiments on R2R-CE, RxR-CE, and a real robot demonstrate consistent gains over the backbone.
