---
type: rss-capture
created: 2026-08-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.12228
published: "Thu, 13 Aug 2026 00:00:00 -0400"
---

# Towards Automated Domain Model Extraction from Source Code using Heuristics and Open-Source LLMs

> Nguồn: https://arxiv.org/abs/2608.12228 · 📅 Thu, 13 Aug 2026 00:00:00 -0400

arXiv:2608.12228v1 Announce Type: new 
Abstract: Large language models (LLMs) have recently shown strong capabilities for code understanding, making them promising for reverse engineering domain models from source code. However, state-ofthe- art proprietary LLMs cannot be used in many industrial contexts due to privacy and confidentiality constraints, while compact open-source LLMs that can run locally are limited by their context window and cannot process large code bases directly. In this paper, we propose an automated approach to extract domain models from source code using lightweight, locally deployable LLMs. Our method combines structural and semantic heuristics with iterative LLM-based reasoning to overcome context limitations. By progressively analyzing ranked subsets of code elements, the approach identifies domain concepts and refines domain boundaries without requiring full-system context. Our approach achieves high F1-scores on a dataset of ten projects, each comprising a curated domain model and its corresponding implementation, while remaining fully executable on locally deployable LLMs. This makes it particularly suitable for reverse engineering tasks in privacy-sensitive industrial environments.
