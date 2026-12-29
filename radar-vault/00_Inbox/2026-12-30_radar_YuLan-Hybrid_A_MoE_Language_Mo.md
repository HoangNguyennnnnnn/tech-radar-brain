---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43935
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# YuLan-Hybrid: A MoE Language Model with Hybrid Linear and Sparse Attention

> Nguồn: https://arxiv.org/abs/2612.43935 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43935v1 Announce Type: new 
Abstract: Pre-training large language models (LLMs) remains computationally demanding, posing significant barriers to research groups with limited access to large-scale computing infrastructure. In this report, we present YuLan-Hybrid, a 34B-parameter Mixture-of-Experts (MoE) language model with 2B activated parameters per token, developed under constrained computational resources. YuLan-Hybrid integrates linear and sparse attention mechanisms to improve the computational efficiency of long-context modeling and supports context lengths of up to 512K tokens. To reduce computational costs, we progressively transform our previously developed 2.42B-parameter dense model, YuLan-Mini, into the target hybrid architecture through three major stages: linear attention conversion, MoE upcycling, and sparse attention conversion, involving approximately 1T additional training tokens in total. Throughout this process, despite severe computational constraints, we systematically explore architectural variants, data curation strategies, and training optimizations, while developing and optimizing our training infrastructure across both GPUs and NPUs. Extensive evaluations of both the base and instructed models show that YuLan-Hybrid is competitive on selected mathematical and coding benchmarks and achieves strong results on the evaluated agentic benchmarks. Related resources will be released at https://github.com/RUCAIBox/YuLan-Hybrid.
