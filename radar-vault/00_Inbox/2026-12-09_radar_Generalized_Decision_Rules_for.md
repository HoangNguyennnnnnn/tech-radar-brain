---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2405.14973
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Generalized Decision Rules for Short- and Long-Term Storage Management in Power Systems

> Nguồn: https://arxiv.org/abs/2405.14973 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2405.14973v3 Announce Type: replace 
Abstract: Energy storage, central to renewable integration, poses a multistage stochastic problem typically solved by stochastic dual dynamic programming (SDDP), which requires convex stage problems and stage-wise independent uncertainty, and whose bound only certifies the first-stage decision. However, high-fidelity alternating-current (AC) dispatch, which is increasingly desirable for operating power grids, is nonconvex. To address this functionality gap, this paper proposes two-stage generalized decision rules (TS-GDR) that map realized data to decisions and whose training is a two-stage stochastic problem whose second stage evaluates the decision rule per scenario. Two-stage deep decision rules (TS-DDR) are TS-GDR that use a time-invariant recurrent network to represent the mapping. Under reasonable assumptions, their training decomposes into parallel stage problems, whose duals yield the cost gradient of the predicted decisions. While SDDP must be re-solved at each decision, TS-DDR requires one neural network evaluation and one stage optimization. On the Bolivian hydrothermal system, where SDDP with conic cuts is nearly optimal, TS-DDR operates within 0.15% of SDDP, and outperforms affine rules and model-free reinforcement learning. On a 793-bus battery system, where no convex approximation is both accurate and tractable, TS-DDR improves the best SDDP policy and exhibits orders-of-magnitude runtime gains.
