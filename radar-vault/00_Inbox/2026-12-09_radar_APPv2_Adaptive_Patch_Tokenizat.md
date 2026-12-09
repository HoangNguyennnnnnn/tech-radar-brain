---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11789
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# APPv2: Adaptive Patch Tokenization for Joint Operator Learning of Ship Flow and Hull Pressure

> Nguồn: https://arxiv.org/abs/2612.11789 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11789v1 Announce Type: cross 
Abstract: Iterative ship hydrodynamic design requires simultaneous evaluation of free-surface flows and hull surface pressures, yet the high computational cost of high-fidelity computational fluid dynamics simulations restricts rapid assessment across candidate hull forms and speeds. When processing large-scale, non-uniform dual-domain samplings, neural operators must balance discretization flexibility, computational efficiency, and fine local physical details near the hull waterline. We propose APPv2 and construct APP-OFormer by combining adaptive patch partitioning tokenization with an OFormer backbone for joint dual-domain operator learning. Guided by a hull-disturbance spatial prior, APP performs generalized quadtree partitioning across the free-surface domain and parameterized wetted hull surface, applying quadrature-weighted integral aggregation to condense dense samplings into a compact unified token sequence. Coupled with explicit operating-condition encoding and continuous coordinate queries, APP-OFormer jointly predicts five-channel free-surface fields and wetted-hull surface pressure coefficients. Evaluated on ShipBenchv2 under a matched forward computational budget, APP-OFormer uses 625 backbone tokens and achieves a Flow NRMSE of 59.79% and a Hull $C_p$ RMSE of 0.0372. These results establish a neural operator tokenization method that balances efficiency and accuracy to support rapid ship hydrodynamic performance prediction. Our code and dataset are publicly available at https://github.com/wenhuahuo/APP-v2
