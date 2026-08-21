---
type: rss-capture
created: 2026-08-20
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.18486
published: "Thu, 20 Aug 2026 00:00:00 -0400"
---

# WhiteMatter: All-to-All Cross-Layer Connections via KV Mixing

> Nguồn: https://arxiv.org/abs/2608.18486 · 📅 Thu, 20 Aug 2026 00:00:00 -0400

arXiv:2608.18486v1 Announce Type: new 
Abstract: In a Transformer, each layer attends to past tokens only through KV produced at its own depth, despite the presence of deeper representations during autoregressive decoding. Feedback architectures allow shallow consumer layers to attend to KV produced by deeper past-token representations, but give all consumer layers the same fixed connection patterns to source layers. We propose WhiteMatter, which connects every attention layer to the representations from all layers of each past token, with connection weights that can vary across consumer layers and adapt to the source token. For each token, a router implements these connections by mixing its $L$ layer states into $k$ KV channels that are cached for subsequent tokens; each consumer layer attends to one of the channels. The number of channels $k$ controls the KV-cache size. Setting $k
