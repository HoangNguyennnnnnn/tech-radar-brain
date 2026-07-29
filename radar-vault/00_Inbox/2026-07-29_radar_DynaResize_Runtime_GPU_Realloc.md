---
type: rss-capture
created: 2026-07-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.22614
published: "Tue, 28 Jul 2026 00:00:00 -0400"
---

# DynaResize: Runtime GPU Reallocation for Disaggregated LLM Post-Training

> Nguồn: https://arxiv.org/abs/2607.22614 · 📅 Tue, 28 Jul 2026 00:00:00 -0400

arXiv:2607.22614v1 Announce Type: new 
Abstract: RL-based LLM post-training increasingly disaggregates Rollout and Training across separate GPU resources, but static GPU partitioning suffers from severe pipeline bubbles under long-tail rollout latency. We present DynaResize, a runtime GPU reallocation system that dynamically switches GPUs between Rollout and Training to balance stage execution times without changing RL semantics. DynaResize decomposes resizing into fine-grained operations and removes non-startup-critical work from the critical path through communicator reuse, bounded state staging, and hysteresis-based resizing. Experimental results show that DynaResize can improve end-to-end throughput by 66.5% and reduce total execution time by 33% over the optimal static configuration, while hiding 27% of role-switching overhead.
