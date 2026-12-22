---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30355
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Native Sparse DeltaNet: Scaling Recurrent State via Hardware-Aligned Paging

> Nguồn: https://arxiv.org/abs/2612.30355 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30355v1 Announce Type: new 
Abstract: Linear attention compresses sequence history into a fixed-size recurrent state, enabling linear-time processing yet bounding long-context recall. Sparse recurrent memory expands state capacity without increasing per-token computation, but row-wise addressing introduces scattered memory accesses that limit hardware efficiency. We introduce Native Sparse DeltaNet (NSD), a purely recurrent, linear-time architecture that organizes recurrent memory into hardware-aligned 4 KiB matrix pages and shares a learned within-page update direction across selected pages. To mitigate associative interference, NSD separates read-only pretrained memory from zero-decay, copy-on-write session memory and gates session updates with local prediction residuals. We derive an exact block-sparse WY algorithm for parallel training. Our analysis predicts that doubling the number of memory rows or halving the write rate doubles the memory horizon at fixed mean write strength. At 0.13B and 0.4B, NSD achieves the highest mean zero-shot accuracy across ten benchmarks. At 64K, our 1.3B model pretrained on 4K-token sequences raises mean RULER answer-token accuracy from 20.9% to 53.0% and lowers PG19 perplexity from 44.99 to 40.52 relative to 3:1 KDA + Full GQA. In single-needle retrieval, peak GPU memory stays at 10.56 GiB as the sequence grows from 128K to 10M tokens. Finally, 4 KiB-aligned paging accelerates block-sparse WY training by 5.9x and enables host-resident session decoding, cutting GPU memory by up to 85% while retaining over 96% of GPU throughput.
