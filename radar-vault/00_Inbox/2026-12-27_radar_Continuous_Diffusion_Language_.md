---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40371
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Continuous Diffusion Language Models Can Beat GPTs on Intelligence Tasks

> Nguồn: https://arxiv.org/abs/2612.40371 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.40371v1 Announce Type: new 
Abstract: Continuous diffusion language models (CDLMs) generate multiple text tokens by jointly denoising continuous token representation sequences. This multi-token prediction property distinguishes CDLMs from autoregressive (AR) GPT-style large language models, which generate one token at a time. In this paper, we show CDLMs can outperform the AR baseline without next-token prediction (NTP) verification. We adapt a pretrained Qwen3-0.6B checkpoint into \ours{} (Flow Mixture-of-Transformers), a double-stream architecture that pairs a causal prefix encoder with a dedicated Transformer for jointly denoising the continuous representations of the next token block. At inference, we introduce Intrinsic Adaptive Commitment (IAC) as a decoding strategy, which uses confidence along the denoising trajectory to decide how many leading tokens to commit. Without NTP verification, \ours{} with IAC achieves \textbf{\color{blue}52.44\%} pass@1 on HumanEval and \textbf{\color{blue}78.85\%} accuracy on GSM8K, surpassing Qwen-SFT (\textbf{\color{blue}50.61\%} and \textbf{\color{blue}78.01\%}, respectively), an AR baseline obtained by supervised fine-tuning the same checkpoint on the same instruction data. Moreover, a CDLM trained to beat AR on its own naturally serves as a strong drafter for speculative decoding. Trained at block size $B=64$ (10 denoising steps), \ours{} averages \textbf{\color{blue}15.97/13.98} accepted draft tokens per proposal on HumanEval/GSM8K under strict greedy verification with its own NTP head, and \textbf{\color{blue}28.33/25.78} under top-$p$ verification with single-token repair---revealing substantial parallel efficiency potential.
