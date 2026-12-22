---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29912
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# A Cold-Start, Regime-Aware Workflow for Time-Series Decomposition

> Nguồn: https://arxiv.org/abs/2612.29912 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29912v1 Announce Type: new 
Abstract: Finding smooth variance components in a time series is a common step in time series analysis. Analysts often assume that such trend or periodic structure exists and decompose the raw data without first verifying that assumption; a plausible component can then be retained even when the underlying variation is stochastic, with consequential effects on model selection and interpretation. This paper presents \pkg{tseda}, an exploratory workflow for a human analyst examining an unfamiliar, regularly sampled univariate series. \pkg{tseda} tells the analyst whether smooth underlying structure is supported and decomposition is warranted. If decomposition is appropriate, it proceeds with the decomposition. When the analysis indicates stochastic persistence or noise, it directs the analyst instead toward methods suited to those processes.
This paper presents a systematic evaluation of the workflow using real-world dataset assessments and simulation studies. The real-world datasets are curated benchmark inputs with expectations that are independently documented, domain-supported, or prespecified for the benchmark. The ten agreement results measure agreement with that curated benchmark, not universal process-identification accuracy or ten independently verified process truths. The simulation studies deliberately include edge cases that expose workflow vulnerabilities. The software uses reasonable default thresholds, which can be refined for a specific use case. These thresholds are not universal. Vulnerability calibration should therefore follow the same application-specific approach: it is not possible to provide universal vulnerability calibration, and users can apply the methods illustrated in this paper to characterize behavior for their intended application.
