---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26034
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# ReTree: Reusing Target-Scored Branches for Training-Free Speculative Decoding to Accelerate LLM Inference

> Nguồn: https://arxiv.org/abs/2612.26034 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26034v1 Announce Type: new 
Abstract: Speculative decoding accelerates large language model inference by drafting tokens cheaply and verifying them in parallel. When exact tree verification stops at a mismatch, the decoder can leave a target-supported sibling and its already scored descendants unused. We propose ReTree, a training-free decoder that checks how often a candidate appeared at a mismatch with the same target token, compares their target probabilities at the current node, and applies a stop-token guard. ReTree continues along a recovered branch using the original logits within the same tree budget. A request-local path prior guides candidate allocation. At temperature 0 with a 16-node budget, ReTree achieves 9.3-10.5% higher decoding speedup and 11.8-12.9% greater mean accepted length than DDTree, averaged over seven tasks on Qwen3-4B and Qwen3-8B. On 400 held-out MATH-500 problems, greedy accuracy remains close to DDTree's on both models. On Qwen3-4B, the speedup advantage over DominoTree is more pronounced at larger tree budgets. The ablations show a speed gain from sibling recovery.
