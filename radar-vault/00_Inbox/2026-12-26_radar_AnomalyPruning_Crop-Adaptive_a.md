---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40326
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# AnomalyPruning: Crop-Adaptive and Attention-Distilled Token Pruning for Industrial Anomaly Detection with Large Multimodal Models

> Nguồn: https://arxiv.org/abs/2612.40326 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40326v1 Announce Type: new 
Abstract: Large multimodal models for industrial anomaly detection use high-resolution multi-crop inputs to capture global structure and local details. However, the additional visual tokens substantially increase computational cost. Existing pruning methods exploit relationships among visual tokens or LLM attention. Yet uniform pruning across crops may discard anomaly evidence, and shallow attention can be affected by positional bias. We propose AnomalyPruning, a two-stage visual token pruning framework that consists of pre-LLM redundancy reduction and task-relevant token selection within the LLM. First, we introduce Redundancy-Aware Budget Allocation, which estimates the redundancy of each crop. Based on the redundancy of each crop, we adaptively allocate token budgets across crops for pre-LLM pruning. Second, Attention-Distilled Token Pruning trains a lightweight shallow branch to predict deep-layer text-to-vision attention, enabling accurate task-relevant selection at the shallow layer. Experiments with LLaVA-OneVision-7B on MVTec AD and MMAD demonstrate an improved trade-off between classification accuracy and latency. At a 70% target pruning ratio, AnomalyPruning achieves 91.01% accuracy on MVTec AD, only 0.17 percentage points below the unpruned model, while reducing latency by 67.63%. On MMAD, it increases accuracy from 60.85% to 62.02% and reduces latency by 64.21%. Code is available at https://github.com/HUST-SLOW/AnomalyPruning.
