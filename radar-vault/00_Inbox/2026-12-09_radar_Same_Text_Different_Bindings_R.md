---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12618
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Same Text, Different Bindings: Relational Memory in Contextualized KV States

> Nguồn: https://arxiv.org/abs/2612.12618 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12618v1 Announce Type: new 
Abstract: Two conversations can yield the same summary even when they assign a project to different teams. Can a language model still tell which team is responsible once the original conversation is gone? We show that the key-value(KV) states of summary tokens can preserve relationships that the text leaves unstated. We introduce CarryKV, a training-free method that retains the states computed in the original context and repositions their keys for reuse in a new context. We evaluate CarryKV using controlled entity and value lists and NatRel, a collection of 120 pairs of synthetic conversations spanning eight everyday relations. Within each pair, we swap the values assigned to two entities while keeping the memory and question tokens identical. We measure dual recovery, the fraction of swapped entities for which the model answers correctly in both histories. On NatRel, we compare CarryKV with head-wise SnapKV across 13 models at equal KV budgets. When the question is unknown at cache construction, CarryKV achieves higher dual recovery on all 13 models, averaging 80.3% versus 39.9% for SnapKV using the full memory to select source tokens. When the question is known, both methods exceed 92% mean dual recovery on that question. Reusing the same caches for other questions yields 81.4% for CarryKV and 19.2% for SnapKV.
