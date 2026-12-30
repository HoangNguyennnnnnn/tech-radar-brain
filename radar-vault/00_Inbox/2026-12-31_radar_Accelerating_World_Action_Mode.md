---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.46000
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Accelerating World Action Models at Test Time via Parallel Sampling

> Nguồn: https://arxiv.org/abs/2612.46000 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.46000v1 Announce Type: new 
Abstract: World Action Models (WAMs) offer a promising approach to robot learning, but iterative sampling incurs substantial inference latency, limiting closed-loop responsiveness. Fast samplers and caching methods reduce the number or cost of model evaluations but typically retain sequential sampling dependencies. We present DASH, a training-free framework that accelerates pretrained WAMs through parallel trajectory refinement with action-aware acceptance. DASH initializes denoising states using joint video-action velocity extrapolation from the last accepted state and refines multiple positions concurrently through Picard iteration, reducing sequential execution depth. Its acceptance criterion uses offline-calibrated sensitivities to estimate how sampling inconsistencies in both modalities contribute to final-action deviation from sequential sampling. It accepts a contiguous prefix whose cumulative estimated contribution satisfies position-dependent budgets, determining how far the sampling window advances. Our approach achieves $1.89$-$2.66\times$ wall-clock speedups on RoboTwin 2.0 and $1.75$-$2.04\times$ on LIBERO-Plus over sequential sampling across multiple WAMs, while maintaining comparable task performance. Evaluation on three real-world manipulation tasks of increasing difficulty demonstrates a favorable performance-latency trade-off.
