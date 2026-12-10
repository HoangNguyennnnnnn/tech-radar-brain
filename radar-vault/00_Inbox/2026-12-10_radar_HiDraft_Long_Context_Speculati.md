---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14420
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# HiDraft: Long Context Speculative Decoding with Hierarchical Drafter KV

> Nguồn: https://arxiv.org/abs/2612.14420 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14420v1 Announce Type: new 
Abstract: Speculative decoding drafters have moved to sliding-window attention to bound their KV memory and drafting time at long context, but a window cannot read distant context, and acceptance length falls by up to 43% at 256K tokens. We present HiDraft, a training-free, lossless method that gives a sliding-window drafter distant context at the memory and drafting time of its window. In every verification pass, the target's attention selects the pages of distant context that the drafter reads, and a hierarchical drafter KV keeps unselected pages in host DRAM and fetches selected ones while verification runs. Across eleven drafter-target pairs, HiDraft decodes up to 2.6x faster than the sliding window, and it raises the mean speedup of DFlash2 over the target from 2.82x to 4.04x. It also enhances full-attention drafters at long context, making DSpark decode 45% faster at 256K tokens. In concurrent serving, HiDraft supports 2.2x more requests than GPU-resident selection at a step latency close to the window's. Our code is available at https://github.com/sharar-project/HiDraft.
