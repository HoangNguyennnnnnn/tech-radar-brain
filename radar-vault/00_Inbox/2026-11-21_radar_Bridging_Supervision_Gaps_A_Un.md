---
type: rss-capture
created: 2026-11-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2601.17747
published: "Fri, 20 Nov 2026 00:00:00 -0500"
---

# Bridging Supervision Gaps: A Unified Framework for Remote Sensing Change Detection

> Nguồn: https://arxiv.org/abs/2601.17747 · 📅 Fri, 20 Nov 2026 00:00:00 -0500

arXiv:2601.17747v3 Announce Type: replace 
Abstract: Change detection (CD) identifies surface changes from bi-temporal remote sensing imagery. Depending on annotation budgets and application contexts, real-world change labels take heterogeneous forms: pixel-level masks, image-level labels, unlabeled samples, or mixtures of these supervision types. However, most existing CD methods target a single supervision paradigm and cannot leverage complex annotation scenarios. To tackle this challenge, we present UniCD, a unified change detection framework that accommodates supervised, weakly supervised, unsupervised, and mixed-supervision learning within a single network. To bridge supervision granularity gaps, we design Supervision-Anchored Cross-Granularity Prototype Propagation, which constructs class-specific prototypes from pixel-level annotations and transfers reliable change semantics to image-level labeled and unlabeled samples. We further design Multi-source Consistency Rectification to filter unreliable pseudo labels and selectively recover informative pixels through multi-source evidence and cross-view consistency. Experiments on LEVIR-CD, WHU-CD, and CLCD demonstrate that UniCD consistently outperforms conventional mixed training, improving the average IoU by 3.02 percentage points across different mixed-supervision settings, while achieving state-of-the-art performance under individual supervision settings.
