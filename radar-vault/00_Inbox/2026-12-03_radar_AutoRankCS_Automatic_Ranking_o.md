---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.04124
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# AutoRankCS: Automatic Ranking of Clustering Systems through LLM Judges

> Nguồn: https://arxiv.org/abs/2612.04124 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.04124v1 Announce Type: new 
Abstract: Evaluating text clustering typically requires gold labels, which are expensive to obtain at scale. We present AutoRankCS, a reference-free framework that decomposes clustering quality as two prompt-based judgement tasks: precision (are a cluster's items mutually coherent?) and recall (were equivalent items wrongly split apart?). Together, these reveal whether a system over-merges unrelated items or over-splits coherent ones, with item-level judgements that illustrate each failure. Given competing clustering systems over the same corpus, AutoRankCS samples a small subset of items, obtains binary LLM judgements on each axis, and ranks systems by the fraction of items judged error-free. This reference-free ranking reproduces the gold B3 metric ordering at Kendall tau=0.76 for precision and tau=0.57 for recall across six dataset families (where tau=0 indicates no association and tau=1 perfect agreement). Importantly, judging roughly 5-10% of a corpus already suffices to preserve the full system ranking. Our results hold across two backbone LLMs tested as judges.
