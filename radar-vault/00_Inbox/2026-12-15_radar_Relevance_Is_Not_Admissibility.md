---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17649
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Relevance Is Not Admissibility: When Does Source Conditioning Help Web Fact Verification?

> Nguồn: https://arxiv.org/abs/2612.17649 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17649v1 Announce Type: new 
Abstract: Web retrieval ranks evidence by relevance, whereas fact verification must decide whether retrieved evidence is adequate for adjudicating a claim. We study this post-retrieval gap with Provenance-Aware Fact Checking (PA-FC), a fixed-evidence framework that preserves the retrieved set and order while describing each item along four dependent axes: claim--evidence relation (F1), source family and leakage sensitivity (F2), a source-level trust prior derived from F2 (F3), and item-level provenance and evidential-role cues combining F2/F3 with visible item properties (F4). These signals are serialized into one compact line per item and jointly consumed with the original evidence; removing this line yields the matched evidence-only control. We evaluate PA-FC on AVeriTeC, PubHealth, RAGuard, and LIAR-RAW using Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct. Across these different evidence settings, PA-FC improves over the corresponding reference pipelines. Strictly matched comparisons reveal why baseline and pipeline differences must be separated from the effect of source conditioning. The improvements are concentrated in decisions involving mixed, insufficient, or partial support. Information-group ablations and relation-controlled comparisons show that structured source, provenance, and evidential-role information adds value beyond the claim--evidence relation alone. In the relation-controlled comparison, the full description is strongest across all four datasets. We further examine source conditioning with respect to source resolution, source diversity, and fact-check exposure.
