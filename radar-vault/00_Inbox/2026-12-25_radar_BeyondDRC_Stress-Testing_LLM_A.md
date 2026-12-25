---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.35410
published: "2026-12-23T00:00:00.000Z"
---

# BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout

> Nguồn: https://arxiv.org/abs/2612.35410 · 📅 2026-12-23T00:00:00.000Z

👍 36 (Hugging Face Daily Papers) · code: https://github.com/LiixTT/BeyondDRC — Passing basic verification covering DRC, LVS, parasitic extraction, and post-layout SPICE simulation is the standard success criterion for LLM-generated analog IC layouts. Yet "verified" agent layouts can still fail or degrade severely under layout-dependent and reliability effects. Existing benchmarks miss this gap: they lack open same-verifier human references and grade visible specs, area, or geometric heuristics rather than stress-induced circuit degradation. We introduce BeyondDRC, an open benchmark of 30 SkyWater SKY130A analog circuits anchored by 248 hours of full-custom human-expert reference layouts. BeyondDRC scores verified layouts with Stress-Win%, a strict Pareto win rate built on five representative, deterministic first-order physical stress tests: via redundancy, electromigration, resistive substrate coupling, process gradient, and well proximity effect. Across 270 runs of nine LLM agents, frontier models pass basic verification on 86.7%--100% of circuits, whereas all six non-frontier models fail every large circuit (>60 devices). Under held-out stress evaluation, however, 94.5% of passing agent layouts fall behind human experts on at least one stress test. Omission of via redundancy is near-universal, and even beyond vias, 45.9% still trail on at least one of the other four physical stress tests. Overall, human experts lead the strongest agent by a significant 15.0 percentage points on Stress-Win%. Finally, we evaluate test-time interventions to close this gap. Visual feedback alone fails to reduce stress-test losses, while in-loop stress diagnostics face high solver runtimes and tend toward reactive local patches. By contrast, concise layout guidelines sharply cut these losses at zero stress-solver cost.
