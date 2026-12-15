---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17627
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Is Multi-View Always Better? PRISM-ECG:Evaluating Representations for ECG Classification

> Nguồn: https://arxiv.org/abs/2612.17627 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17627v1 Announce Type: new 
Abstract: Multi-view representations have been used to improve ECG classification. However, the transformations defining each view are often chosen ad hoc, while controls for model capacity and ensemble effects are frequently overlooked, leaving unclear which representations benefit different tasks and whether gains arise from view diversity itself. We present PRISM-ECG, a systematic evaluation of 12 ECG transformations into series, image and graph views under a common protocol, with task-specific view selection and a final evaluation registered before accessing the test sets. Across three datasets, gradient boosting on selected views achieves AUROC close to MiniROCKET using mathematically defined features. On PTB-XL, a graph neural network achieves AUROC within 0.3 points of a 33.6M-parameter CNN with 58$\times$ fewer parameters. In a post-hoc analysis, its fusion with Inception1D outperforms that CNN and achieves a similar point estimate to the next-best fusion, Inception1D + ResNet1D101, with approximately 34$\times$ fewer parameters. On Chapman--Shaoxing, explicit rhythm features remain strongest, illustrating the task dependence of representation utility.
