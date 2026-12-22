---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32186
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM

> Nguồn: https://arxiv.org/abs/2612.32186 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32186v1 Announce Type: new 
Abstract: Hybrid language models interleave fixed-size linear recurrence with softmax attention to bound long-context KV-cache memory during serving. Yet evicting historical KV entries while retaining valid recurrent states drives hybrid models into severe repetition loops, whereas pure-attention controls remain stable. Across nine hybrid families, we find that a zero initial linear state maps any boundary word to a shared sink key and a non-zero sink value. Carrying either short-convolution or recurrent state across an eviction seam erases this trigger and strips the boundary sink across layers. Because downstream recurrent layers also depend on that non-zero sink value, zero-value virtual sinks that work on pure Transformers still induce state drift in hybrid models. This diagnosis leads directly to \textsc{ReSink}, a training-free rule that evaluates only the boundary token from a zero linear state while passing prefix states to all subsequent tokens. \textsc{ReSink} uses no extra KV slots or special tokens, avoids RoPE drift on pinned sinks, and adds under $0.7\%$ latency overhead. Across seven KV eviction policies, three sparse routers, long-video QA, and mid-CoT reasoning, \textsc{ReSink} consistently outperforms prior sink remedies without extra KV slots. It maintains stable perplexity and loop-free generation up to $1\text{M}$ tokens, and integrates directly into unmodified vLLM and SGLang to substantially improve valid goodput.
