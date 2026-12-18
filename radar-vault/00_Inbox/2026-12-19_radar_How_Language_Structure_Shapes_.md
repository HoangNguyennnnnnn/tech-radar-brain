---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27812
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# How Language Structure Shapes Cross-Lingual Model Merging

> Nguồn: https://arxiv.org/abs/2612.27812 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27812v1 Announce Type: new 
Abstract: Weight-space model merging transfers reasoning from English into underrepresented languages without joint retraining, yet succeeds unevenly across languages and architectures. Across 30 languages spanning 15 families and 15 scripts, three dense model families, and two training objectives, we show that cross-lingual parameter interference obeys a Tripartite Depth Law: middle layers preserve positively aligned reasoning circuits in all 30 languages, while early and late layers diverge. At scale, this divergence is governed by a base model's pretrained activation alignment to English and its subword entropy rather than static URIEL typological distances. We also uncover an orthogonal norm-dominance failure mode in which language updates silently outweigh task updates even under matched budgets. Across 22 pairwise MGSM evaluations and simultaneous multi-language merges, one-line per-matrix norm capping (SCE-Norm) beats all eight 2023-2025 baselines -- including DELLA, TSV-Merge, and Iso-C -- reaching 51.38% pairwise and 58.39% in multi-language merges. Adding soft tripartite protection (Diag-SCE-Norm) leads across multilingual backbones at 59.58% and proves strictly required to halt English code-switching on fragmented scripts.
