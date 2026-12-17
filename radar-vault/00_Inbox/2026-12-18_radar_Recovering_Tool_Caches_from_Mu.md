---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25827
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Recovering Tool Caches from Mutable Contexts via Projection Steering

> Nguồn: https://arxiv.org/abs/2612.25827 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25827v1 Announce Type: new 
Abstract: Long-horizon agents solve complex tasks through multi-turn tool calling, where tool responses dominate the trajectory tokens and incur substantial prefill costs. Under periodic context compaction, identical tool responses frequently reappear after a different prefix and at different positions, yet they still have to be re-prefilled. Existing Key-Value (KV) cache reuse techniques either require identical prefixes or rely on caches precomputed offline, and thus cannot effectively reuse tool responses produced on the fly. The key challenge is that a cached tool response already encodes the influence of its original prefix, which must be removed and replaced by that of the new prefix at a lower cost than full recomputation, especially for hybrid models whose recurrent states compress the prefix and the response jointly. To this end, we propose Reprise, which steers the cached hidden states of tool responses along the mean representation directions of the original and new prefixes, rebuilding both the KV caches and the recurrent states with only a few recomputed tokens. On SWE-Bench Pro and BrowseComp-Plus, Reprise stays within 1.66% of full recomputation in mean accuracy across Pi and Codex. Meanwhile, it outperforms the state-of-the-art baseline by up to 8.00% and reduces its agent timeout rate by up to 47.17%, while recontextualizing long tool responses 1.46x faster.
