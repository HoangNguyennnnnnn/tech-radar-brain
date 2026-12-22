---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31693
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# In Sync, In Order: Synchronized Monotone Phases for Ordinal Contrastive Learning

> Nguồn: https://arxiv.org/abs/2612.31693 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31693v1 Announce Type: new 
Abstract: Ordinal contrastive learning pulls together examples with close grades and pushes apart distant ones, but leaves the predictor to convention: an order-agnostic loss, a preset switch, joint training, or k-NN. Existing methods miss ordering at two levels: the predictor has a non-monotone loss or none, and the encoder is kept at its last epoch or chosen by a loss or error, while the order of its representation peaks early and erodes. We extend monotonicity to the representation, prove which contrastive losses satisfy it, and propose Synchronized Ordinal training (SyncOrd), a training pipeline for any ordinal contrastive loss that trains encoder and classifier in phases ended by a plateau of a weight or validation signal, switching once (Single-SyncOrd) or back and forth (Multi-SyncOrd), uses a monotone classification loss, and rolls each module back to its most ordinal state. On eight image datasets, six held out from tuning, five losses, and five frozen vision and vision-language backbones, Multi-SyncOrd lowers the average mean absolute error and raises the rank correlation between embedding and label distances by up to 27% and 39% over the original protocols, improving both in all 25 loss-backbone pairs, with higher accuracy. Of SyncOrd's parts, the rollback keeps the representation ordinal, plateau-ended phases make predictions more ordinal than a preset switch, and switching back and forth bounds the cost of a mistimed switch.
