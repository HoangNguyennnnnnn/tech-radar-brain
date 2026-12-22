---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30707
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# EvoLog: Tracking Knowledge Evolution with Logs for Retrieval-Augmented Generation

> Nguồn: https://arxiv.org/abs/2612.30707 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30707v1 Announce Type: new 
Abstract: Corpus evolution in retrieval-augmented generation (RAG) systems causes retrievers to return facts that have since changed or become outdated, leading generation models to produce incorrect answers. Existing methods typically address this issue indirectly through index rebuilding, append-only updates, or heuristic downweighting, without explicitly modeling the state transitions in knowledge validity triggered by corpus updates. We argue that outdated knowledge is fundamentally a state-tracking problem. Linking each update to the corresponding existing knowledge and explicitly recording its state transitions in an evolution log allows the retriever to directly identify and exclude invalid information. This reduces reliance on the generation model to distinguish invalid evidence after retrieval. Based on this insight, we propose EvoLog, a log-driven RAG framework for dynamic knowledge bases. EvoLog preserves original documents as direct evidence for retrieval and generation, while evolution logs model the relationships between them as they evolve. It organizes query-specific views of original evidence together with logged evolution information, incorporating knowledge evolution into both retrieval and generation. Experiments on multiple dynamic RAG benchmarks show that EvoLog improves answer quality under outdated-evidence interference and source deletion and restoration, with an F1 gain of 22.43 points over Matched Vanilla on HoH. In addition, EvoLog supports efficient incremental updates by avoiding full index rebuilding.
