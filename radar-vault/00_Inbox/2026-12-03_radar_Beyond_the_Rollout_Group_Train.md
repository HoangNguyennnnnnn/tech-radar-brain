---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03272
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions

> Nguồn: https://arxiv.org/abs/2612.03272 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03272v1 Announce Type: new 
Abstract: In reinforcement learning for language agents, the current rollout group can provide too few comparable actions for informative step-level credit assignment. Past rollouts offer additional references, but their outcomes must be interpreted in relation to the current decision context and action. We introduce CRISP, which turns past action--outcome relationships into signed credit for current responses. Inspired by instance-based learning theory, CRISP retrieves comparable past turns using the decision question and decision conditions, and relates their actions to the current choice through a policy-conditioned action kernel. Credit reflects whether the current action aligns more strongly with actions from successful or failed rollouts, allowing the same historical references to support different update directions for different current actions. Our analyses show that these historical comparisons complement current-group supervision and provide informative evaluations of newly sampled responses. Experiments on WebShop, ALFWorld, and Search QA demonstrate that CRISP achieves competitive performance across all three benchmarks.
