---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27611
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Uncovering the Agentic Cost of Low-Rank Compression

> Nguồn: https://arxiv.org/abs/2612.27611 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27611v1 Announce Type: new 
Abstract: Low-rank factorization reduces the per-call computation and memory required by large language model (LLM) agents, but its effects on agentic capabilities remain poorly understood. We introduce LACE to systematically evaluate how low-rank factorization affects five agentic capabilities---workflow generation, tool use, complex instruction following, long-context understanding, and interactive real-world application. Experiments with several low-rank factorization methods show that they degrade the evaluated agentic capabilities, with substantial score drops on our long-context understanding and interactive real-world application benchmarks. To investigate these performance drops, we compare the behavior of full and compressed models during multi-turn task execution and find that compressed agents fail to reuse relevant information already available in their interaction history and repeat unsuccessful actions despite error feedback from the environment. To complement this behavioral analysis, we further examine how low-rank factorization affects attention-weight distributions. Our results show that compressed query/key projections shift attention-weight distributions away from those of the full model. We also find that moving a compressed agent's attention weights halfway toward those of the full model during decoding increases its average task progress. Guided by these findings, we investigate whether the performance losses of low-rank compressed agents can be mitigated using recovery strategies, including longer recovery, logit distillation, and AttnAlign, which aims to align the compressed model's attention-weight distributions with those of the full model. AttnAlign improves agent performance in most of the evaluated settings without adding extra parameters or inference-time operations.
