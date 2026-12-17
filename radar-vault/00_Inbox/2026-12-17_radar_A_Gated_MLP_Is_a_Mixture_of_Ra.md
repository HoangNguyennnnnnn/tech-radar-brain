---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23584
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# A Gated MLP Is a Mixture of Rank-1 Experts

> Nguồn: https://arxiv.org/abs/2612.23584 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23584v1 Announce Type: new 
Abstract: We show that gated MLPs and mixture-of-experts (MoE) layers, two standard components of modern AI models, are more closely related than commonly recognized. In fact, a gated MLP is a special case of an MoE layer. To be precise, a gated MLP of hidden width $m$ is functionally equivalent to an MoE with $m$ rank-$1$ experts whose router uses the same gating function as the gated MLP. This equivalence holds for any activation function and with top-$k$ routing. Conversely, an MoE whose experts are gated MLPs can be computed with a single wide gated MLP and a router. In practice, the difference between gated MLPs and MoE layers is therefore a matter of design: how expressive to make each expert and how sparse to make the gating function.
