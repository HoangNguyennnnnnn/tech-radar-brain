---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.49310
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# tenkai: Throughput-Oriented Batched Sampling-Based Motion Planning on GPUs

> Nguồn: https://arxiv.org/abs/2612.49310 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.49310v1 Announce Type: new 
Abstract: Dataset generation, large-scale evaluation and parallel simulation need many motion plans per second rather than one fast plan. This technical report presents tenkai, an open-source sampling-based motion planner (SBMP) that solves large batches of problems on a single GPU, currently with RRT-Connect. tenkai compiles a robot model into robot-specific GPU kernels and assigns one warp to each problem, with warps taking problems from a shared queue. For example, on simple Panda problems, an RTX 5090 solves 2.2 million problems per second, about 160X the throughput of single-threaded VAMP. Code: https://github.com/HiroIshida/tenkai.
