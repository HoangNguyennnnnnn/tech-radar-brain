---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32220
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Cell-RSI: Recursive Self-Improvement Agents for Cell State Evolution in Embryo Development

> Nguồn: https://arxiv.org/abs/2612.32220 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32220v1 Announce Type: new 
Abstract: Virtual embryo modeling aims to predict how embryonic cells modulate gene expression, organize into 3D tissues, and respond to genetic perturbations. Because single-cell and spatial transcriptomic profiles capture only static snapshots of embryos, uncovering the biological principles that govern cellular evolution across unobserved stages and knockouts remains difficult. Recent autonomous agents can iteratively discover and test such developmental rules from data, yet optimizing a scalar validation score alone can erode cellular heterogeneity or deplete major lineages. To this end, we present Cell-RSI, a recursive self-improvement framework that models each developmental task as constrained cell-state evolution with explicit verification and decision control. Under a fixed policy, toolset, and evaluator, one agent alternates among three roles. The Executor proposes model edits, the Verifier runs matched-seed validation and post-refit biological checks, and the Monitor accepts or rejects updates and logs failures for the next round. Across T1, T2 Embryo, T2 Heart, and T3, Cell-RSI improved local accuracy over baselines while rejecting biologically invalid updates and recovering developmental patterns. On the Phase 3 Agent Track test-set leaderboard of the NeurIPS 2026 Virtual Embryo Challenge, our team, MR-CAS, ranked first with a weighted composite score of 238.34.
