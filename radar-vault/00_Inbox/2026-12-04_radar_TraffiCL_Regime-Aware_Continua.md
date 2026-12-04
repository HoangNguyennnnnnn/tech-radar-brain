---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03686
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# TraffiCL: Regime-Aware Continual Learning for Traffic Forecasting

> Nguồn: https://arxiv.org/abs/2612.03686 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03686v1 Announce Type: new 
Abstract: Large-scale transportation systems continuously generate streams of spatiotemporal data whose distributions evolve over time. Learning from such evolving data requires forecasting models to adapt to emerging traffic patterns while preserving and reusing historical knowledge. This is particularly challenging because traffic dynamics exhibit both non-stationarity and recurrence, where similar global traffic regimes may reappear after long intervals while exhibiting different local operating states. Existing continual learning approaches primarily focus on mitigating catastrophic forgetting, while task-specific parameter expansion can increase model complexity and limit knowledge reuse across recurring distributions. To address these challenges, we propose TraffiCL, a regime-aware continual learning framework for long-term traffic forecasting. TraffiCL employs a shared Transformer-based forecasting backbone and a hierarchical domain-state routing mechanism to distinguish global traffic regimes from local operating states. Dynamically expandable yet capacity-bounded experts enable selective knowledge reuse and distribution-specific adaptation while controlling model growth. Furthermore, task-balanced historical replay and teacher-guided knowledge retention support continual adaptation and mitigate catastrophic forgetting. We evaluate TraffiCL on eight heterogeneous real-world traffic datasets spanning diverse transportation systems, temporal resolutions, spatial scales, and forecasting horizons. Experimental results averaged over five random seeds (42-46) demonstrate that TraffiCL reduces the dataset-averaged normalized MAE by approximately 5.8% compared with InfLoRA, the strongest continual learning baseline in terms of average normalized MAE across the eight datasets.
