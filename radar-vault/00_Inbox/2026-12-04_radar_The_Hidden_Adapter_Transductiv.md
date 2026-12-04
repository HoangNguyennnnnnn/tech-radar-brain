---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03549
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# The Hidden Adapter: Transductive Standardisation in Time Series Domain Adaptation

> Nguồn: https://arxiv.org/abs/2612.03549 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03549v1 Announce Type: new 
Abstract: A classifier trained on time series from one person, device or operating condition often performs worse on another. Domain adaptation addresses this problem, but its measured benefit depends on how the input data are prepared. This study examines a preprocessing convention in the released AdaTime benchmark and related implementations: each test file is standardised using its own mean and standard deviation. These statistics use the entire unlabelled test set, even when the model is trained only on source data. Changing only the input statistics raises mean macro-F1 (the class-averaged F1 score) by 4.8-15.0 points across four datasets. Conversely, replacing test statistics with source training statistics reduces scores by 6.1-14.8 points, averaged over four adaptation methods per dataset. Calibration on a separate unlabelled target split produces mean scores close to those obtained with the complete test set. Random offset augmentation during training also reduces the performance gap on activity recognition, but not on bearing fault diagnosis. In controlled online experiments, batch normalisation-based adaptation performs poorly when successive windows belong to the same class. These results support reporting preprocessing, calibration and model adaptation separately, with explicit statements of which target samples are available at inference.
