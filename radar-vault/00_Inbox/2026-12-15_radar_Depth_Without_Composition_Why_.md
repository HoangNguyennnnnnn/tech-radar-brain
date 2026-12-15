---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17704
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Depth Without Composition: Why Pretrained Looped Language Models Fail Latent Two-Hop Reasoning

> Nguồn: https://arxiv.org/abs/2612.17704 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17704v1 Announce Type: new 
Abstract: Dense language models frequently store two related atomic facts yet fail to combine them within a single forward pass, a discrepancy termed the compositionality gap. A prominent mechanistic hypothesis attributes this failure to insufficient remaining depth: the bridge entity is resolved too late in the forward pass for downstream layers to retrieve the second fact, as evidenced by partial repairs when late hidden states are patched back into earlier layers. Pretrained looped language models repeatedly apply a shared layer stack across R iterations, structurally routing intermediate hidden states back into earlier layers. Testing whether native depth recurrence closes this gap, we find that it does not. Across 52,827 real-fact queries and both public pretrained looped families (Ouro-1.4B/2.6B and Huginn-3.5B), additional loops raise single-hop atomic accuracy while conditioned composability fails to surpass dense baselines and drops near zero on co-occurrence-free queries. Under controlled synthetic fine-tuning on fictional facts, latent accuracy remains zero on unseen test compositions even as per-loop probing shows the bridge entity becoming progressively more decodable across loops. Causal interventions across both Ouro and Huginn establish why: each loop recomputes its prediction from prompt-prefix states rather than reusing the previous loop's last-position state, and that last-position state remains unable to drive second-hop prediction even when source-entity re-reading is masked. We conclude that current looped training recipes do not incentivize cross-loop reuse of intermediate factual states: models continue to recompute from prompt tokens across loops, and latent bridge representations, even when formed, fail to trigger the second hop.
