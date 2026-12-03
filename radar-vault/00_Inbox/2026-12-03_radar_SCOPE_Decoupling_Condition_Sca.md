---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02463
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# SCOPE: Decoupling Condition Scaffolds from Diffusion Targets for Probabilistic Traffic Imputation

> Nguồn: https://arxiv.org/abs/2612.02463 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02463v1 Announce Type: new 
Abstract: Probabilistic traffic imputation requires modeling temporal and cross-sensor dependencies under incomplete observations. Contiguous sensor outages reduce local context and complicate the construction of informative conditions for diffusion models. We present SCOPE, a boundary-scaffolded conditional diffusion model that combines an explicit representation of observed boundaries with original-signal generation. A fixed bidirectional scaffold provides a reference for missing entries without requiring a separately trained pre-imputer. The denoiser integrates structured state-space modeling with parallel temporal and sensor attention, and reverse diffusion reconstructs missing values while preserving observations. Experiments on PeMS08 show that SCOPE achieves the lowest error in five of six test metric--pattern combinations, including all three block-missing metrics. Relative to CSDI, block-missing MAE, MSE, and CRPS decrease by 21.61%, 47.59%, and 22.51%, respectively. Removing the scaffold or sensor attention increases block-validation MAE by 10.76% or 42.19%. These results demonstrate the effectiveness of combining explicit boundary conditioning with temporal and cross-sensor dependency modeling for probabilistic traffic reconstruction.
