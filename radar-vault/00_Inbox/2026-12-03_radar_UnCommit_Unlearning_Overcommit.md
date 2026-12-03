---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03002
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# UnCommit: Unlearning Overcommitment to Reduce Hallucinations in Large Language Models

> Nguồn: https://arxiv.org/abs/2612.03002 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03002v1 Announce Type: new 
Abstract: Large language models often hallucinate, producing fluent yet incorrect answers rather than acknowledging uncertainty. A large body of prior work mitigates this problem by improving model capability and factual grounding, incorporating external evidence, and encouraging abstention under uncertainty. Despite these efforts, recent research suggests that, even with error-free training data and explicit abstention examples, models retain a persistent tendency to generate plausible but unsupported continuations under common training and evaluation practices. We call this tendency overcommitment. We propose Unlearning Overcommitment (UnCommit), a post-training framework that treats overcommitment as a behavioural tendency to be suppressed, thereby reducing hallucinated answers. UnCommit estimates a low-dimensional representation subspace in which overcommitment is distinguishable from legitimate answering and general instruction-following, then trains a lightweight LoRA adapter to redirect overcommitted representations toward abstention while preserving desired behaviours. Across dense and Mixture-of-Experts (MoE) models and diverse benchmarks, UnCommit reduces hallucinations through appropriate abstention, achieving a 9.6-percentage-point reduction in false commitment rate over the strongest baseline, while also reducing hallucinated responses on unseen factual benchmarks and largely preserving legitimate answering behaviour.
