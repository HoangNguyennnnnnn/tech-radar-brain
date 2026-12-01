---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35853
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# Latent Distribution Modeling for Source Localization under Training-Inference Observation Mismatch

> Nguồn: https://arxiv.org/abs/2611.35853 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35853v1 Announce Type: new 
Abstract: Source localization seeks to infer the origins of network propagation processes, with applications to tracing misinformation in social networks. Recent discriminative methods exploit temporal propagation sequences to directly predict source probabilities, but models trained on such sequential observations typically require temporal propagation sequences to remain available during inference. However, in practice, although complete sequences can be used for offline training, collection delays often restrict timely inference to the use of a single observed snapshot. The resulting observation mismatch induces a distributional shift between dynamics-enriched training representations and snapshot-based inference representations, degrading source localization performance. To address this challenge, we propose Temporally Guided Latent Refinement (TGLR). During training, node features are encoded into latent distributions, and temporal dynamics guide residual refinement of the resulting distributions. A latent diffusion model is then trained to broaden the resulting latent distribution and capture its structure. During inference, test-time adaptation uses the trained diffusion model as a distributional prior to adapt snapshot-based latent representations toward the dynamics-enriched distribution. We also construct Twitter25, a real-world dataset incorporating quoting interactions, to evaluate source localization on richer propagation structures. Extensive experiments across thirteen simulated and real-world propagation settings demonstrate the effectiveness of TGLR under the training-inference observation mismatch, with an average relative F1 improvement of 3.1% over baseline methods. The code and datasets are available at https://github.com/DancinPuppet/TGLR.
