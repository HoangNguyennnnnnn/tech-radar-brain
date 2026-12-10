---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14034
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# ParetoPush: Expanding the Accuracy-Efficiency Frontier of Search Agents Beyond Their Natural Rollouts

> Nguồn: https://arxiv.org/abs/2612.14034 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14034v1 Announce Type: new 
Abstract: Search agents must balance answer accuracy against the cost of tool calls. Existing methods optimize this trade-off over the policy's natural rollouts, treating the frontier of sampled endpoints as the best the policy can reach, and judge each search step only by its correctness or necessity. We instead track how answer reliability changes as tool calls accumulate along a single path, and find that confidence in the gold answer often peaks at an intermediate stop and then declines. Many natural endpoints are thus dominated by an earlier, cheaper, and more reliable stop on the same path, so the policy's true frontier lies within its paths rather than at their endpoints. Building on this finding, we propose ParetoPush. Its reliability--efficiency rewards use gold-answer confidence to penalize only the calls made after the most reliable stop on each path. Prior work that forces answers on prefixes turns them into rollout-level rewards or a separate stopping controller, neither of which tells the policy where to stop. ParetoPush instead introduces a joint gradient update that distills these earlier stops into the policy at the token level while GRPO reinforces its best natural rollouts. On four multi-hop QA benchmarks, ParetoPush improves accuracy while substantially reducing tool calls, and achieves the highest Pareto hypervolume on every benchmark.
