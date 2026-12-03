---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03025
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Pale Blue Dot on a Dime: Compute-Efficient Foundation Model Pretraining for Remote Sensing

> Nguồn: https://arxiv.org/abs/2612.03025 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03025v1 Announce Type: new 
Abstract: The rapid proliferation of Earth observation platforms has produced an unprecedented volume of unlabeled satellite imagery, creating new opportunities for self-supervised pretraining of remote sensing foundation models. In practice, however, training is increasingly constrained by compute rather than data availability. Ground sample distance and the uneven distribution of visual structure across the Earth's surface make training-content selection an important part of compute allocation. We present a compute-aware framework for remote sensing foundation model pretraining that combines scaling studies, dataset mixing, and interest-guided sampling to improve representation quality under constrained computational budgets. Our sampling approach precomputes lightweight interest sidecars for large raster scenes using GPU-based image statistics and uses offline epoch plans to prioritize structurally informative chips throughout training while remaining fully compatible with existing masked autoencoder pipelines. In the recorded campaign comparison, offline interest-guided pretraining reaches a validation-loss threshold of 0.15 using approximately 49% of the reported tokens required by conventional sampling. At the shared reported 5,000-step checkpoint, the interest-guided campaign achieves 13.00 percentage points higher EuroSAT classification accuracy and 11.50 points higher DIOR-R detection mAP. Together with our scaling and dataset-mixing studies, these results inform practical training decisions under constrained compute budgets.
