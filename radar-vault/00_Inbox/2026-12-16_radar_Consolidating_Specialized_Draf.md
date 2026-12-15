---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19412
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Consolidating Specialized Drafters for Multi-Domain Speculative Decoding

> Nguồn: https://arxiv.org/abs/2612.19412 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19412v1 Announce Type: new 
Abstract: In speculative decoding (SD), draft model accuracy has been a primary determinant of end-to-end autoregressive LLM generation performance. However, training a centralized, general-purpose drafter may not be feasible for inference providers due to service-level agreement constraints and data privacy concerns. Consequently, individual entities train and provide specialized drafters tailored to their respective workload domains. The coexistence of multiple specialized drafters within a shared inference environment introduces hardware efficiency challenges, as their sequential execution increases the latency of the generation pipeline. To address these challenges, we propose a framework that leverages model merging to consolidate multiple domain-specific drafters into unified proxies representing different combinations of workload domains. This framework enables inference providers to co-schedule requests from different domains within a single draft generation pass, potentially at the expense of a lower token acceptance rate. We evaluate our framework on an NVIDIA A100 GPU using the Qwen3-8B and DeepSeek-V2-Lite model families, considering workloads from five distinct domains and training five specialized EAGLE-3 drafters for each model family. Despite a mean acceptance-rate reduction of 14.1 percentage points relative to unmerged specialists across five domains and both model families, five-way DARE merging at $\gamma=3$ achieves mean generated-token throughput gains of $1.33\times$ (Qwen) and $1.24\times$ (DeepSeek) over routed drafting, and $1.14\times$ and $1.19\times$ over autoregressive generation, averaged across batch sizes 8, 16, and 32.
