---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2605.26184
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# GAC: Noise-Aware Adaptive Mixing for Hybrid SFT-RL Post-Training

> Nguồn: https://arxiv.org/abs/2605.26184 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2605.26184v3 Announce Type: replace 
Abstract: Hybrid post-training combining supervised fine-tuning (SFT) and reinforcement learning (RL) is the standard paradigm for aligning large language models, yet fixed mixing schedules cannot adapt when the relative noise of the two signals evolves. We derive a noise-aware mixing weight $\mu^*$ by minimizing an MSE upper bound on the mixed stochastic gradient, yielding a closed-form that balances gradient noise variance and SFT-RL disagreement. Building on the token-wise reweighting of CHORD, the practical Guided Adaptive Controller (GAC) adds EMA smoothing, a schedule prior, and capped updates around this estimator, with all statistics estimated online from existing training tensors. The noise-aware controller alone outperforms the best rule-based controller by +3.0 percentage points on AMC; the full system reaches +3.8pp over HPT on AMC (and +2.3-3.9pp across math, code, science, and logic benchmarks), while reducing KL-drift area by 28% and large pre-cap candidate-shift events by >80% relative to an uncapped controller (and >50% vs. rule-based/MTL baselines), at < 1% overhead. Gains persist across 1.5B to 14B scales. v3 Revision Note: Figures 2-3 replace earlier illustrative curves with verified measured evaluations from our open Qwen3.5-4B release, and mathematical/statistical errata are corrected. Resources: https://huggingface.co/YueLinHu/GAC-Qwen3.5-4B and https://github.com/deepnovacore/GAC.
