---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31929
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Method-Level Bug Prediction: How Far Are We?

> Nguồn: https://arxiv.org/abs/2612.31929 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31929v1 Announce Type: new 
Abstract: Software bugs are costly to locate and fix, making method-level bug prediction (MLBP) an appealing approach to identifying defect-prone methods and reducing developer effort. Progress in MLBP has been hindered by three persistent chal- lenges: inaccurate bug labels, unrealistic evaluation, and reliance on hand-crafted features. We revisit MLBP at scale across 100 open-source Java projects by addressing all three challenges within a unified pipeline. We clean labels through LLM-based untangling, producing Noisy and Less-Noisy dataset variants; enrich metric-based features with source-code embeddings; and evaluate under two realistic settings: Inception, predicting de- fects at method introduction, and Evolution, predicting defects as methods evolve. Cleaner labels show statistically significant improvement in inception-time prediction, lifting MCC from 0.13 to 0.16, with smaller but consistent gains in the evolution setting. Fused embeddings push validation MCC and buggy- class F1 to 0.26 and 0.29 at inception, but the gains do not survive testing. With severe class imbalance and weak cross- project generalization, the best model in the inception setting reaches only 0.18 MCC. In the evolution setting, embeddings perform worse than the tabular baseline (0.12 vs. 0.15). Even with cleaner labels and richer features, no model exceeds an MCC of 0.224 on held-out data, and MLBP remains far from practical use. Closing this gap likely requires learning methods designed for extreme class imbalance and per-project adaptation
