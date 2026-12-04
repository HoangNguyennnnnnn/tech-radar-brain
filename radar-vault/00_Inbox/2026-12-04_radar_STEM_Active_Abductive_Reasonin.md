---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03803
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# STEM: Active Abductive Reasoning for Long-Horizon Sparse State Evolution via Spatio-Temporal Episodic Memory

> Nguồn: https://arxiv.org/abs/2612.03803 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03803v1 Announce Type: new 
Abstract: Long-horizon sparse state evolution reasoning seeks to explain how environments, infrastructure, and biological states evolve from sparse, asynchronous observations. Unlike dense video understanding, this setting provides fragmented snapshots separated by long temporal gaps and acquired under varying conditions, requiring models to distinguish genuine state evolution from observation-induced pseudo-change. Existing Video-LLMs, long-context VLMs, and retrieval-based memory systems remain limited because they assume temporal continuity, accumulate context indiscriminately, or retrieve evidence using generic semantic similarity. We propose Spatio-Temporal Episodic Memory (STEM), a training-free active abductive reasoning framework that separates evidence acquisition from report generation using uncertainty-triggered memory access, scale-decoupled spatio-temporal memory nodes, anchor-constrained retrieval, physics-aware gating, and retroactive consolidation. We further introduce Historical Abductive Spatio-Temporal Evolution (HASTE), a trajectory-level benchmark spanning remote sensing and longitudinal medical imaging, in which models must retrieve, validate, and integrate historical evidence into grounded evolution reports. Across three open-weight and two closed-API backbones and representative long-context, retrieval, graph-memory, and agentic-memory baselines, STEM improves temporal grounding, semantic alignment, key-event coverage, and logical coherence while generally reducing severe hallucinations and Inference Peak VRAM on open-weight backbones.
