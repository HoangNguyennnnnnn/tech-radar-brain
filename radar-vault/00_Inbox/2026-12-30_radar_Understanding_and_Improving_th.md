---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44815
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Understanding and Improving the Reliability of Completion Claims in Agentic Program Repair

> Nguồn: https://arxiv.org/abs/2612.44815 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.44815v1 Announce Type: new 
Abstract: LLM-based coding agents are increasingly deployed for repository-level program repair, and developers act on their completion claims to decide whether to review a patch, schedule another attempt, or close the issue. However, a passing patch and a trustworthy completion claim are different outcomes: agents can report success after nearly every attempt, and evaluations that score only patch acceptance cannot reveal how much a success claim tells a developer. To address this limitation, we propose an evidence-carrying evaluation framework that treats each delivery as a patch paired with a claim and explicitly separates the reporting decision from patch generation and from the evidence supporting each recorded outcome. Holding submitted patches fixed, we replay reporting policies on 1,296 archived assignments, screen direct repairs with new issue-specific behavioral checks that the agents unseen, and audit patch and execution identity behind every label, thereby isolating what a check filters from what a revision changes. We validate the framework on 24 SWE-bench Verified issues across twelve agent--model configurations and three repair workflows. We show that the direct success signal retains only 263 passing patches against 261 expected under uniform selection (at most 269 attainable), while an independent behavioral check raises claim precision from 43.5\% to 54.3\% without losing any supported claim. Furthermore, a provenance audit of 2,341 executions reveals that five official-gate claims remain unverified. These results demonstrate that reliable repair evaluation must establish what a check filters, what a revision changes, and which execution supports the reported outcome.
