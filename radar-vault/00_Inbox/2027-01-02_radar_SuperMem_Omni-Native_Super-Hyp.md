---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.51000
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# SuperMem: Omni-Native Super-Hypergraph Memory for LLM Agents

> Nguồn: https://arxiv.org/abs/2612.51000 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2612.51000v1 Announce Type: new 
Abstract: Long-term memory lets a frozen large language model (LLM) agent answer from experience beyond its context window, which is increasingly omni-modal: text, images, audio and video. Agent memory has grown from flat stores to hypergraphs and from text to all modalities, yet hypergraph memories index only text, while all-modal ones stay flat or pairwise. This leaves three challenges: modality collapse in storage, the modality gap in recall, and repetition and revision in update. To address them, we propose SuperMem, an omni-native super-hypergraph memory that binds each unit's text and native media in one first-level hyperedge and nests units into second-level episode hyperedges, with no extra LLM call. Its joint cross-modal recall credits each modality only above its own per-query median and delivers whole units with raw media, while conservative consolidation merges repeats and supersedes revisions without deleting any unit. On nine text, multimodal and omni-modal benchmarks, SuperMem has the best average against 13 memory baselines on each of three frozen backbones, with a mean margin of 9.5 points over the strongest. Our software and data are publicly available at https://github.com/LHRLAB/SuperMem.
