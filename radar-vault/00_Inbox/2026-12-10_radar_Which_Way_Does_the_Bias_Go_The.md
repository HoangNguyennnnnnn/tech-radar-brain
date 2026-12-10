---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14065
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR

> Nguồn: https://arxiv.org/abs/2612.14065 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14065v1 Announce Type: new 
Abstract: Reward-dependent sampling is widely used in reinforcement learning with verifiable rewards to avoid uninformative rollout groups, yet its implied objective often remains unclear. In this paper, we introduce an implied-objective calculus that maps sampling procedures and gradient estimators to their implied prompt-level objectives. Under binary rewards and group-mean centering, we prove that dynamic refill, as used in DAPO, preserves the relative prompt weights of the underlying estimator up to a global scaling factor. Although refill retains prompts of intermediate difficulty more frequently, this shift is exactly offset by the conditional gradients of the retained groups. We further show that a broad class of fixed-size estimators can realize only polynomial prompt weights, ruling out exact realization of logarithmic and log-odds objectives. To overcome this limitation, we propose stopped-sum, an adaptive estimator that samples until both reward outcomes appear and sums the gradient contributions of all sampled rollouts using a predictable baseline. Without a rollout cap, stopped-sum exactly induces the objective logit(p)-p. A finite cap smoothly limits the emphasis on prompts with extreme success probabilities, providing interpretable control over the implied objective through the rollout budget. Experiments with Qwen2.5-Math-1.5B on GSM8K and MATH levels 3--5 validate the predicted sampling and gradient allocation. Under a hard rollout cap, stopped-sum improves benchmark pass@1 over GRPO under both training distributions, maintains pass@32 on three of five benchmarks, and significantly improves it on one. A fixed-size control on MATH500 attributes most of the pass@1 gain to the predictable baseline, with the remaining gain associated with adaptive stopping.
