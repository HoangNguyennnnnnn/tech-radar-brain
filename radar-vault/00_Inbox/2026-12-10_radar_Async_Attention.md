---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13771
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Async Attention

> Nguồn: https://arxiv.org/abs/2612.13771 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13771v1 Announce Type: new 
Abstract: Long-context LLM decoding is slow and memory-intensive since layers wait for attention to read a growing KV cache that fills scarce GPU memory. We introduce asynchronous attention (async attention), which delays the use of attention outputs to later steps, taking attention off the critical path. During decode, async attention can run in parallel with subsequent layers, be batched across adjacent tokens to share KV-cache reads, or run as sparse attention/retrieval on CPU over an offloaded KV cache / vector database, hiding its latency while keeping GPU memory usage constant. Prefill and sequence-parallel training are not sped up. We run controlled ablations at a scale of ~12B-parameter MoEs and ~3.5T training tokens. Average accuracy drops by 0.3 percentage points. In exchange, across context lengths of 128k-10M, async attention reduces the attention decode latency by 1.9-4.9x (dense on GPU), 3.3-7.5x (sparse on GPU), and at least 52-124x (sparse on CPU).
