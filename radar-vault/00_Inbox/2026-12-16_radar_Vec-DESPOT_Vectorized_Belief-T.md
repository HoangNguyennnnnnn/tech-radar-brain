---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19910
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Vec-DESPOT: Vectorized Belief-Tree Search on CPUs for Online POMDP Planning

> Nguồn: https://arxiv.org/abs/2612.19910 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19910v1 Announce Type: new 
Abstract: Partially observable Markov decision processes (POMDPs) let robots plan under a wide range of real-world uncertainties, including action failures and perception errors. However, online search is expensive. We present Vec-DESPOT, a parallel CPU planner that applies single instruction, multiple data (SIMD) vectorization to full, closed-loop POMDP planning, supporting both numerical and symbolic POMDPs. It stores beliefs in a structure-of-arrays layout and vectorizes model simulation across sampled scenarios. For symbolic models, it packs states and observations into machine words and evaluates transitions and observations with bitwise operations. It combines multi-threaded search of a shared belief tree with dynamically batched, vectorized leaf rollouts. We evaluate Vec-DESPOT on classical numerical benchmarks, table-top tasks modeled from real robot execution videos, and long-horizon household tasks over house-scale scene graphs. Vec-DESPOT achieves near-$100\%$ success with $0.1$s of planning per decision and substantially outperforms strong parallel planners in discounted return. On large-scale household tasks, Vec-DESPOT achieves up to $789.7\times$ the tree construction throughput of sequential DESPOT, and its discounted return at $0.1$s exceeds that of DESPOT at $10$s. Vec-DESPOT substantially outperforms Vec-QMDP, the closest prior work, on tasks that require active information gathering.
