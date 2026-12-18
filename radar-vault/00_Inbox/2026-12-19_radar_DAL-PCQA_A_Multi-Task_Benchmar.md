---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27810
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# DAL-PCQA++: A Multi-Task Benchmark for Distortion-Level and Language-Driven Point Cloud Quality Assessment

> Nguồn: https://arxiv.org/abs/2612.27810 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27810v1 Announce Type: new 
Abstract: Point Cloud Quality Assessment (PCQA) methods traditionally focus on predicting overall perceptual quality scores, providing limited insight into the types and severity of individual distortions. Moving toward interpretable and explainable PCQA requires evaluating whether models can identify these distortions and describe them accurately. We introduce DAL-PCQA++, an extended distortion-aware, language-annotated benchmark comprising 3,542 point clouds from four established PCQA datasets. It covers eleven annotation categories with severity or texture-identifiability levels, overall quality labels, and structured natural-language descriptions. We construct 46,046 instruction-style question-answer pairs spanning distortion presence detection, severity estimation, dominant distortion identification, overall quality classification, and quality description. Evaluation of six multimodal large language models shows that task-specific fine-tuning improves performance across these tasks, while zero-shot performance remains limited under the evaluated protocol. Models using rendered views generally outperform the evaluated point-based models in severity estimation and overall quality prediction. However, rare geometric distortions remain difficult to detect, and fluent quality descriptions can contain incorrect distortion attributes, highlighting the gap between readable explanations and perceptual accuracy. DAL-PCQA++ advances the development and evaluation of interpretable quality assessment by measuring how accurately models identify and communicate specific perceptual degradations. The dataset is publicly available at https://github.com/swarna96/DAL-PCQA-PP.
