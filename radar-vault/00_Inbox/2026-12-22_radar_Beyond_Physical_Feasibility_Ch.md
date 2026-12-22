---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30418
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Beyond Physical Feasibility: Choquet-Calibrated Behavioral Admissibility for Constrained Diffusion Planning

> Nguồn: https://arxiv.org/abs/2612.30418 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30418v1 Announce Type: new 
Abstract: Diffusion planners capture multimodal robot behaviors, but their generated trajectories may violate constraints introduced after training. Physical projection can enforce these constraints but may also move a trajectory away from all demonstrated strategies. We study this \emph{feasible-but-implausible} failure mode and propose Choquet-Calibrated \textbf{I}nformation \textbf{A}ggregation for \textbf{B}ehavioral \textbf{P}rojection (Choquet-IABP), a test-time framework that requires no retraining of the diffusion planner. The method separates operational feasibility from behavioral admissibility. For each behavior mode, six normalized signals describe diffusion-prior support, route compatibility, goal progress, clearance, smoothness, and temporal consistency. A Sugeno-$\lambda$ Choquet fuzzy integral captures non-additive interactions among these signals. Split-conformal calibration then sets a data-driven admissibility threshold for each mode. At execution, mode-conditioned lexicographic projection sequentially minimizes behavioral violation, dynamics mismatch, and deviation from the original proposal. Physical-only projection and a safe stop provide fallbacks. On the D3IL benchmark, \method{} achieves high performance across four unseen constraint settings, improving all behavioral diagnostics and reducing constraint violations. On D3IL-Pushing, it also increases normalized behavior entropy from $0.55$ to $0.80$ relative to physical projection. A conflict stress test further shows that the method exposes incompatibility when no demonstrated behavior mode remains feasible.
