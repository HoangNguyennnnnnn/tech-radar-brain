---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32195
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ParameterWord: A Word-like System for Parametric Documents

> Nguồn: https://arxiv.org/abs/2612.32195 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32195v1 Announce Type: new 
Abstract: With advances in document parameterization, parametric knowledge offers new possibilities for knowledge-model interaction. Yet, maintaining parametric documents across revisions remains underexplored, raising an important and key question: can we organize, edit, and manage parameterized knowledge just as we would with Word documents? To this end, we propose Parametric Word (ParameterWord), an interactive word-like system for parametric documents comprising three core components: (i) PW-Document organizes documents into global and local text blocks and schedules their compiled parameter blocks through Adaptive Rank Block Scheduling (ARBS) for selective access and local updates, enabling Word-like operations on parametric documents. (ii) PW-Compiler compiles these text blocks and their revisions into parameter blocks, supporting different knowledge representations (LoRA and KV) and compilation methods (gradient optimization and hypernetwork generation). (iii) PW-Studio provides an interface for users to directly edit, query, and manage parametric documents. We construct a parametric document operation dataset comprising 190 documents, 1,195 edit events, and 8,365 probes. Across 380 sampled edit events, all locally optimized compiler variants achieve 100% supervised target write accuracy and 64.34%-90.26% lifecycle operations accuracy. Activating the correct knowledge blocks yields 95.83%-100% accuracy on unseen paraphrases, demonstrating the feasibility of ParameterWord and opening new possibilities for interacting with model-side knowledge as editable documents.
