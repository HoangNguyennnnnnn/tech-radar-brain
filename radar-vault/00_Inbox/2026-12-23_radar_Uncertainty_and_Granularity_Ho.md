---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32137
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Uncertainty and Granularity: How Supervision Shapes Model Calibration

> Nguồn: https://arxiv.org/abs/2612.32137 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32137v1 Announce Type: new 
Abstract: Model calibration measures how well model-predicted probabilities align with empirical correctness. Existing work has largely attributed miscalibration (the mismatch between predicted and empirical probabilities) to model architecture, optimization, and training dynamics, while the role of supervision signals has received less attention in calibration research. Standard machine learning pipelines typically discard information about multi-annotator uncertainty and label-space granularity, aggregating annotator judgments into a so-called ground truth label or collapsing fine-grained ordinal annotations into yes or no decisions to fit downstream applications. This obscures annotator disagreement, ambiguity, and the distinction between prototypical and borderline cases. In this study, we investigate how supervision target construction affects calibration along two dimensions: multi-annotator uncertainty and label-space granularity. Our experiments across six NLP datasets and eight models demonstrate that soft supervision, which captures empirical multi-annotator uncertainty, improves predictive performance and calibration. Furthermore, compared to binary soft supervision, full ordinal soft supervision provides additional calibration gains and improves prediction consistency across independent runs. Reliability diagrams and temperature-scaling analyses reveal that hard supervision produces overly concentrated predictive distributions. Although temperature scaling reduces this sharpness, it does not match the calibration achieved by ordinal soft supervision. Ultimately, these findings highlight that supervision representation is a foundational design choice that shapes the calibration of NLP systems, rather than a mere preprocessing step.
