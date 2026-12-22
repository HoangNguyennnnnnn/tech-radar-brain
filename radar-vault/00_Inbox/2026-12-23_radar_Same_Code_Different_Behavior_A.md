---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33345
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Same Code, Different Behavior: A Controlled Mutation Study of Code--Documentation Inconsistency in Coding Agents

> Nguồn: https://arxiv.org/abs/2612.33345 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33345v1 Announce Type: new 
Abstract: Coding agents frequently read repository documentation during multi-step execution, yet code and documentation may become inconsistent during software evolution. Prior studies examine code--documentation inconsistency primarily under fixed contexts or single invocations, leaving its impact on long-horizon agent execution unclear. We propose FABI, the first reality-grounded controlled mutation \textbf{F}ramework for studying repository-level \textbf{A}gent \textbf{B}ehavior under code--documentation \textbf{I}nconsistency. Grounded in historical inconsistencies, FABI identifies task-relevant mutation locations, models semantic scope and repository distribution, and prioritizes informative mutations through behavior-guided exploration.
We apply FABI to SWE-Agent, Codex, and OpenCode to investigate execution behavior and failure mechanisms. We find that (1) inconsistency affects more than task success: 32.7\%--41.6\% of resolved runs exhibit documentation-induced behavioral deviations, yet agents explicitly recognize the conflict in at most 7.54\% of affected runs; (2) agent harnesses can shape how inconsistency propagates into downstream actions and failures; and (3) cross-entity inconsistencies are harder to recover from, while increasing stale-replica coverage amplifies the impact of inconsistency. These findings motivate verifying documentation-derived assumptions against executable evidence, evaluating agent behavior beyond task success, and synchronizing duplicated documentation as a consistency unit. We demonstrate the practical utility of FABI through an edit-boundary verification mechanism that achieves a 45.7\% repair pass@1 on held-out failed executions. Our work establishes code--documentation inconsistency as an important factor in repository-level agent execution and provides actionable guidance for designing and evaluating reliable coding agents.
