---
type: rss-capture
created: 2026-08-06
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.02611
published: "Wed, 05 Aug 2026 00:00:00 -0400"
---

# KernelBrain: Coarse-to-Fine, Budget-Aware Search for Agentic GPU Kernel Optimization

> Nguồn: https://arxiv.org/abs/2608.02611 · 📅 Wed, 05 Aug 2026 00:00:00 -0400

arXiv:2608.02611v1 Announce Type: cross 
Abstract: Automating GPU kernel optimization remains difficult in practice: generated variants can violate correctness constraints, runtime measurements are noisy, and search often stalls early. We present a practical optimization agent that combines LLM-guided mutation, adaptive resource allocation, policy-gated evaluation, and profiler-informed diagnosis. The system screens many candidates with low-cost evaluation and allocates higher-fidelity budget only to promising survivors to optimize and evolve GPU kernels. On important Triton kernel generation tasks, this design improves both kernel quality and search efficiency, reaching 0.88x-6.72x speedup over PyTorch and up to 1.4x speedup over the state-of-the-art kernel agent, with up to 48% lower optimization time.
