---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32185
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Extract Broadly, Calibrate Locally: Formulation-aware Multi-Fidelity Learning for Flame-Retardant Polymers

> Nguồn: https://arxiv.org/abs/2612.32185 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32185v1 Announce Type: new 
Abstract: For flame-retardant polymers, fire performance depends strongly on laboratory-specific experimental conditions. Literature data therefore require calibration before they can support reliable prediction in a target laboratory. We address this challenge by introducing a reusable flame-retardant literature database together with a laboratory-specific calibration framework. We formulate the setting as literature-to-laboratory multi-fidelity learning, in which heterogeneous literature records provide broad supervision, while a limited number of controlled laboratory measurements define the target experimental domain. A staged language-model pipeline reconstructs complete formulation-level records from full-text scientific papers and links them to the corresponding fire-performance measurements. The pipeline extracts 5,417 consolidated formulation records from 535 papers on ethylene-vinyl acetate (EVA) and related polyolefin composites. Preliminary experiments show that models trained directly on the literature achieve competitive zero-shot performance in categorical fire-performance prediction but generalize poorly to quantitative laboratory measurements. To bridge this gap, we combine commensurability-weighted pooling and constrained positive-affine transfer using a Bayesian posterior weight. 38 EVA formulations are prepared under controlled experimental conditions for transfer evaluation. Experiments show that our method achieves lower mean RMSE than both standalone backbones in five of the six endpoint-budget comparisons. The literature and laboratory datasets, extraction pipeline, and calibration code are publicly available at https://github.com/zny315/ny_MLmaterials .
