---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23076
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Deep Latent State Propagation for Autoregressive Transformers

> Nguồn: https://arxiv.org/abs/2612.23076 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23076v1 Announce Type: new 
Abstract: We introduce Deep Latent State Propagation (DLSP), a doubled-width Prelude-Core-Coda autoregressive Transformer that passes a continuous latent state directly from near the output of one token to near the input of the next alongside causal self-attention. To train DLSP without distorting its sequential forward trajectory, we compare a parallel W-term Neumann backward solver (Neumann-4) and a batched exact reverse-time BPTT baseline (Reverse-BPTT) against an identical stateless control (NoState) across 35M and 125M models trained on 20B tokens. Carrying a latent state lowers pretraining perplexity by 10.5%-12.4%, carries that gain through instruction tuning, and improves 125M zero-shot accuracy by up to +1.28 pp at no additional per-token decode compute, at the cost of slower prompt prefill and per-step training. During initial constant-LR pretraining, higher token efficiency offsets solver overhead, requiring 13% fewer total training FLOPs to match NoState's Stage-0 loss and reaching wall-clock parity at 125M on RTX 5090 runs (1.04x projected on RTX 4090). Compared to exact Reverse-BPTT, Neumann-4 matches validation loss while running over 2x faster per full-context step (1.7x-1.9x end-to-end on packed runs) with less than half the peak memory. At inference, zero-retraining parallel Picard iteration accelerates single-prompt prefill by up to 20x. Finally, we discuss the alignment-monitoring risk posed by carrying continuous latent states across tokens outside the discrete text stream.
