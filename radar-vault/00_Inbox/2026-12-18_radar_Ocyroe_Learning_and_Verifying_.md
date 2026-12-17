---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26162
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding

> Nguồn: https://arxiv.org/abs/2612.26162 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26162v1 Announce Type: new 
Abstract: Tree-based speculative decoding accelerates autoregressive large language models by verifying branching multi-token continuations in parallel. However, in long-horizon generation with large contexts and extended outputs, draft trees lose speedup to two bottlenecks: uncalibrated drafts discard likely continuations under finite tree budgets, while unified masked verification inflates latency with context length and concurrency. In this paper, we introduce Ocyroe, a framework that addresses both bottlenecks across draft-tree training and verification. For training, Ocyroe distills draft-tree models from soft target distributions over full trajectories, supervising both candidate token selection and path-conditional branch scoring so draft probabilities stay calibrated throughout long generations. For verification, Ocyroe decomposes tree attention into an unmasked prefix pass and a masked suffix pass combined via log-sum-exp merging, confining the tree mask to the compact draft tree rather than the full context. Across Qwen3-4B, 8B, and 14B on reasoning, coding, and agent benchmarks in thinking mode, Ocyroe consistently achieves the highest acceptance length and delivers up to 4.19x lossless speedup over autoregressive decoding, with strong gains in long-context and concurrent serving. Code is available at https://github.com/hzeng2000/Ocyroe.
