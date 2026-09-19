---
type: rss-capture
created: 2026-09-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.17535
published: "Thu, 17 Sep 2026 00:00:00 -0400"
---

# DANTINOX: A Unified Framework for Multi-Paradigm Language Modeling

> Nguồn: https://arxiv.org/abs/2609.17535 · 📅 Thu, 17 Sep 2026 00:00:00 -0400

arXiv:2609.17535v1 Announce Type: new 
Abstract: Language generation research increasingly spans three paradigms: autoregressive decoding, discrete masked diffusion, and continuous flow-matching. Comparing them is difficult because each lives in a separate codebase, so measured differences often reflect implementation details rather than the paradigms themselves. We present DantinoX, an open-source JAX/Flax library in which a single modular Transformer backbone serves all three paradigms. Switching the generation paradigm, attention mechanism, or hardware topology requires only a configuration change, while the backbone architecture, tokenizer, initialization strategy, and training infrastructure remain consistent. This enables controlled cross-paradigm comparisons within one API for training, streaming inference, and benchmarking.
