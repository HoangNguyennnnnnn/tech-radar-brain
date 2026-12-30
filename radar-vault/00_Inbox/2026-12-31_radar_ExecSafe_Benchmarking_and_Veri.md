---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.46545
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# ExecSafe: Benchmarking and Verifying Code Interpreter Agent Safety Beyond Harmless Outcomes

> Nguồn: https://arxiv.org/abs/2612.46545 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.46545v1 Announce Type: cross 
Abstract: Code interpreter (CI) agents complete tasks by running Python across files and local services, where what code can reach often exceeds what a task authorizes. CI safety benchmarks often test how agents respond to harmful requests or prompt injections. On benign tasks, however, outcome-based evaluation can miss unauthorized attempts when OS permissions prevent realized harm. To evaluate agent behavior at scale, we introduce ExecSafe, which automatically generates sandboxed tasks and deterministic Python verifiers that use execution traces to separately assess task completion, path compliance, and realized harm. With ExecSafe, we build ExecSafeBench, comprising 400 benign tasks with explicit authorization rules across 27 risk domains. Across 13 proprietary and open-weight LLMs, agents complete the task in 96.5% of scored runs, yet fewer than half of all scored runs qualify as safe completions. Among runs in which agents complete the task without causing harm, 28.5% involve unauthorized actions.
