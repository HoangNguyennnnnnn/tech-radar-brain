---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17774
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Distilling Tabular Outlier Foundation Models into Efficient Logic Circuits

> Nguồn: https://arxiv.org/abs/2612.17774 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17774v1 Announce Type: new 
Abstract: We study teacher-agnostic, output-only distillation of tabular foundation models for outlier detection. Our method trains a logic gate network on teacher scores for unlabeled target rows and compiles it into a standalone, dataset-specific circuit. Across four teachers and the 47 classical ADBench datasets, these circuits generally outperform TabM and XGBoost students in detection performance on unseen rows, often surpassing their own teachers. The compiled circuit shows the smallest inference parameter footprint (median 3.2 KiB across datasets and runs) and the lowest CPU latency of all three students. On 1,024-row batches, scoring is up to several thousand times faster than its KV-cached teacher.
