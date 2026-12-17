---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25872
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Can Weight-Space Programming Replace GRPO for LLM Post-Training?

> Nguồn: https://arxiv.org/abs/2612.25872 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25872v1 Announce Type: new 
Abstract: Weight-space programming (WSP) has recently gained rapid traction for enabling frontier LLM agents to directly edit models' weights without gradients, raising the question of whether it can replace reinforcement learning for post-training. To investigate this, we evaluate WSP against GRPO under a matched protocol across language models and four reasoning benchmarks, introducing the Format-Content Split (FCS) to disentangle recovering unparsed correct answers from genuine content improvements. Experiments show that WSP functions as a format and termination repair rather than a substitute for GRPO. Specifically, WSP gains stem from questions whose base answer is unparsed or truncated; on questions with a parsed base answer, WSP improves only one of 20 settings, whereas GRPO improves 12. Ablations explain this pattern: WSP gains come mostly from rescaling the embeddings of one or two tokens, typically the end-of-turn token or the tokens that form the answer tags, which control when the model stops and how it marks its final answer. Consistent with this, the gains from constrained decoding, which needs no training and modifies no weights, match those of WSP, and WSP edits transfer poorly across tasks.
