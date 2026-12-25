---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40294
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Should You Train Your Surgical VFM? An Empirical Study of Freezing, Finetuning, and In-Domain Pretraining

> Nguồn: https://arxiv.org/abs/2612.40294 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40294v1 Announce Type: new 
Abstract: Practitioners applying vision foundation models (VFMs) to surgical tasks face a growing set of design choices they rarely have the compute to validate: which pretraining recipe to use, whether to freeze the backbone or finetune end-to-end, and whether to train from scratch or adapt an off-the-shelf checkpoint. We present a controlled evaluation of eight vision foundation model backbones, both publicly available and pretrained by us on surgical data, across six benchmarks spanning detection, pose estimation, and segmentation, under both frozen-backbone and end-to-end finetuning regimes. Rather than crowning a single best backbone, we ask how a backbone should be used, and we find that how good a backbone's frozen features already are for the task is a useful guide to how aggressively it should be adapted. On both segmentation benchmarks, the backbones with the strongest linear-probe scores are those for which freezing wins. Given an adequate decoder, freezing beats our finetuning recipe by 3.4 to 13.4 mIoU for the four strongest backbones, a result that standard linear-probe evaluations miss because they conflate decoder capacity with backbone adaptation. In-domain pretraining helps largely in the frozen regime, where it is worth roughly 4x the downstream labels for our matched MAE pair. We further show that continued pretraining on a 100k-image in-domain subset recovers most of the benefit of pretraining a surgical VFM from scratch, but only on the target surgery those images resemble. Code and models will be made available.
