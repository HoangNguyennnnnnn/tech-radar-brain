---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2604.09359
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Decoupling cluster membership and label confidence for partial multi-label learning

> Nguồn: https://arxiv.org/abs/2604.09359 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2604.09359v2 Announce Type: replace 
Abstract: Partial multi-label learning (PML) reduces annotation effort by learning from candidate label sets that contain all relevant labels and may include irrelevant ones. However, normalized cluster memberships characterize relative prototype allocation, whereas multiple candidate labels may simultaneously be relevant to an instance. Using such memberships to weight confidence refinement may weaken supervision for relevant labels with low memberships. To address this issue, we propose Decoupling Cluster Membership and Label Confidence for Partial Multi-Label Learning (DC-PML), which separately models prototype allocation and candidate-label relevance using normalized memberships and individually bounded confidences. The two scores jointly weight positive cluster prototype fitting, while prototype-derived soft targets directly supervise label confidences without membership weighting. The refined confidences supervise classifier training and construct positive label prototypes for prototype-guided gated classification. Experiments against seven baselines on 11 datasets across 21 settings show that DC-PML achieves the highest average precision in 18 settings and the lowest or tied-lowest ranking loss in 15. In all four ablation settings, sharing a score for membership and confidence yielded the largest average-precision drop among refinement variants (0.034-0.040). Gating the prototype residual improved average precision by 0.025-0.042 over the ungated classifier.
