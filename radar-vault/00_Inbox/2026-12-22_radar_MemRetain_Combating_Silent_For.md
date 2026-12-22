---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30181
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# MemRetain: Combating Silent Forgetting in Long-Term Memory Construction via Variance-Prioritized Retention Replay

> Nguồn: https://arxiv.org/abs/2612.30181 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30181v1 Announce Type: new 
Abstract: Reinforcement learning (RL) has become an increasingly common paradigm for training LLM memory builders that compress multi-session dialogues into external memory. Yet existing rewards leave retention under-supervised: terminal rewards re-test old facts only once at the end, while dense session-level rewards certify only that newly written content is answerable now. Later memory maintenance can therefore render previously answerable questions unanswerable without these rewards noticing---a failure mode we formalize as silent forgetting and measure with a longitudinal protocol separating never-acquired, stably retained, and silently forgotten outcomes, plus the normalized Memory Retention Length (nMRL). We propose MemRetain, which replays historical questions against the current memory as a retention reward. Uniform replay already reduces forgetting, yet a training-side diagnosis shows that it squanders most of its budget: ${\sim}75\%$ of replay groups score identically across rollouts and carry no retention signal. Variance-Prioritized Replay (VPR) therefore allocates the budget to questions whose cross-rollout answer variance predicts informative GRPO gradients. On LoCoMo, LongMemEval, and PerLTQA, MemRetain reduces the silent-forgetting (SilF) rate by 1.69, 1.33, and 0.61 points over the MemBuilder baseline (RL without replay), while improving end-of-dialogue accuracy and nMRL on all three.
