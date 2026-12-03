---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02950
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# A Label-Free Rule for Choosing Between Fixed, Shaped, and Adaptive Pseudo-Anomaly Sampling in 3D Anomaly Detection

> Nguồn: https://arxiv.org/abs/2612.02950 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02950v1 Announce Type: new 
Abstract: In synthesis-based 3D anomaly detection, pseudo-anomalies provide the detector's only training examples of defects. Yet their parameters are drawn from distributions fixed before training, and whether these distributions should adapt to the detector remains unclear. We propose PHT, a set of three label-free diagnostics (Predictability, Heterogeneity, and Transfer) that use the detector's competence (its point-level AUROC on synthetic defects during training) to decide whether each synthesis factor (severity, count, type, and location) should retain a fixed sampling distribution, be shaped before training, or be adapted during training. Applied to two synthesizers and two detector families (offset prediction and per-point classification), PHT assigns no factor to run-level adaptation under its diagnostic criteria. Direct tests are consistent with this verdict. No tested run-level severity-and-count controller demonstrated an improvement exceeding predefined margin over an open-loop replay of its seed-averaged trajectory, and a location controller did no better than one given shuffled feedback. With offset prediction, competence follows similar trajectories across runs, leaving little run-specific variation for feedback to exploit. We use labels from four development categories to select policy parameters, yielding the Open-Loop Anomaly Factory (OLAF). With the same detector and training budget, OLAF improves point-level AUROC (P-AUROC) over default sampling by 2.8 points on the held-out Real3D-AD categories. With a smaller backbone (23M versus 38M parameters in AF3AD's published configuration), OLAF achieves the highest P-AUROC among the compared published methods on both benchmarks. It achieves 95.4\% on Anomaly-ShapeNet and 91.8\% on the Real3D-AD held-out categories, exceeding the next-best methods by 1.8 and 1.9 points, respectively.
