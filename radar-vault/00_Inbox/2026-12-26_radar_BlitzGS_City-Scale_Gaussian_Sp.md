---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.13794
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# BlitzGS: City-Scale Gaussian Splatting at Lightning Speed

> Nguồn: https://arxiv.org/abs/2605.13794 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2605.13794v3 Announce Type: replace-cross 
Abstract: 3D Gaussian Splatting underpins digital twins, simulation, and aerial mapping, yet city-scale training stays expensive even on multiple GPUs: every iteration must preprocess, communicate, and rasterize an overly dense set of primitives. At each iteration only a small fraction contributes to the loss, and the rest add pure storage, communication, and rasterization overhead. Existing methods target individual costs but not the underlying question: which Gaussians to store on each GPU, render for each view, and keep after early geometry forms?
We present BlitzGS, a distributed 3DGS framework that reduces the active Gaussian workload at three coupled levels. At the system level, it shards Gaussians across GPUs by index parity rather than spatial blocks, avoiding cross-block redundancy, and distributes each render through one cross-GPU exchange to the tile owners. At the model level, it controls the population from both ends of densification: importance-scoring passes prune redundant Gaussians, a lightweight spawn gate withholds candidates predicted not to survive, and the same signal reweights density control. At the view level, a distance-based LOD gate and an importance-based mask trim each camera's active set. On large-scale benchmarks, BlitzGS matches recent baselines in quality while training nearly an order of magnitude faster, in tens of minutes. Our code is available at https://github.com/AkierRaee/BlitzGS.
