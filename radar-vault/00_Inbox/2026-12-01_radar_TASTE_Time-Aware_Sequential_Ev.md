---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35454
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# TASTE: Time-Aware Sequential Evidence Selection with Adaptive Stopping for Time-Sensitive Question Answering

> Nguồn: https://arxiv.org/abs/2611.35454 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35454v1 Announce Type: new 
Abstract: Time-sensitive question answering needs evidence that supports a complete answer under temporal constraints. Temporally relevant candidates may repeat the same information while missing other answer parts, and fixed top-k selection cannot adapt to evidence sufficiency. We propose TASTE (Time-Aware Sequential Evidence Selection), which jointly learns what evidence to select next and when to stop. Its policy uses semantic and temporal features together with the selected evidence to favor complementary support, stop when support is sufficient, or return an empty set when no supporting evidence is available. Supervised warm-start and reinforcement learning encourage sufficient, temporally matched, compact evidence sets. Experiments on two fixed-pool datasets show higher sufficiency and useful rates than ranking baselines at matched evidence counts, lower temporal conflict rates, and cross-dataset transfer. TASTE returns empty sets for 80.9% of unanswerable test questions in TempPool-TimeQA.
