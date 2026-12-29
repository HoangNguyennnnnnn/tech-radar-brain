---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41831
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Kanon: Infrastructure-Level Recursive Self-Improvement for LLM Accelerator Kernels

> Nguồn: https://arxiv.org/abs/2612.41831 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.41831v1 Announce Type: new 
Abstract: Vendor kernel libraries for emerging AI accelerators struggle to keep pace with evolving LLM architectures. Across eight open-weight LLMs and VLMs on two Ascend NPU generations, 51% to 61% of device compute time falls outside linear projections and standard attention, led by irregular MoE gathers, batched small-matrix triangular solves, and short causal convolutions. Tensor compilers and tile DSLs excel on regular dense algebra but lag on dynamic indexing, sequential solvers, and evolving NPU backends, while LLM agents tune isolated shapes against black-box latency through hours of single-chip trial and error that fail to transfer across NPU generations. We present Kanon, a recursive self-improving kernel optimizer for Ascend NPUs. Kanon combines interleaved compute-and-DMA profiling and AI Core pipeline counters with host-screened tree search to synthesize and tune native Ascend C schedules, then distills verified strategies with hardware guards into a knowledge base shared across operators, generators, and chips. We release KanonBench, a 48-operator, 694-case benchmark from 17.5 billion production launches across two Ascend generations, with all 136 verified Ascend C kernels. Kanon outperforms stock CANN on all 136 tasks at 2.35x, 2.39x, and 1.56x workload-weighted harmonic speedup on Ascend 910B2C, 910C, and 950PR. Integrated into PyTorch, these kernels accelerate end-to-end inference by 1.31x to 4.26x (2.22x geometric mean across 14 configurations) and cut time to first token by up to 22.1x and MoE decode time per output token by up to 4.13x.
