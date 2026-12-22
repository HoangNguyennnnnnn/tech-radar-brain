---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31674
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Learning Action-Conditioned World Model through Point Trajectory Forecasting

> Nguồn: https://arxiv.org/abs/2612.31674 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31674v1 Announce Type: new 
Abstract: Predicting how the dynamic world evolves in response to robotic actions is fundamental to policy learning and evaluation. In particular, accurate wrist-view prediction is essential for fine-gained manipulation. While recent video world models have explored joint prediction of external and wrist views, maintaining their geometric and temporal consistency remains challenging, as wrist-mounted cameras undergo continuous viewpoint changes during robotic manipulation, unlike fixed external cameras. Consequently, existing approaches often suffer from cross-view inconsistency, geometric drift, and blurry wrist-view predictions. To address these challenges, we propose an action-conditioned multi-view world model that jointly predicts future visual observations and 3D trajectories, explicitly modeling persistent 3D structure to enable geometrically and temporally consistent future state prediction. Specifically, we introduce a Mixture-of-Transformers (MoT) architecture that facilitates feature sharing and mutual information exchange between visual latent and 3D trajectory prediction. Furthermore, we integrate in-flight inference with diffusion forcing to enable efficient long-horizon autoregressive generation. Extensive experiments on the DROID dataset and our in-lab-collected dual-arm robotic manipulation dataset demonstrate that the proposed framework outperforms state-of-the-art world models by approximately 2.2 dB in PSNR and reduces 3D error by 38.9\%, highlighting its effectiveness in generating high-fidelity and geometrically consistent future observations.
