---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35455
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# FINDER: Studying and Repairing What Test-Time Learning Changes in Deep-Research Agents

> Nguồn: https://arxiv.org/abs/2611.35455 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35455v1 Announce Type: new 
Abstract: Test-time learning (TTL) lets a frozen language-model agent keep improving after deployment by turning its own experience into natural-language lessons read from its context. Its accuracy gains, however, do not reveal what the learned experience changes; this question remains under-explored for deep research, where an agent must repeatedly search, verify evidence, and decide when to answer. We present a process-level study on BrowseComp-Plus: we assign every incorrect trajectory from three frozen backbones a primary failure family and use the same families to classify the behavioral targets of experience learned by two representative TTL methods. Failures are concentrated but model-specific. General-purpose TTL raises accuracy without reliably repairing the dominant families, even though the learned artifacts already cover those families. This coverage-outcome mismatch shows that naming a failure in experience is not sufficient to change the action that produces it. Guided by this finding, we propose FINDER, which organizes experience by the Find, Verify, and Decide stages of the search workflow, diagnoses where a failed rollout diverges from a successful one, grounds a corrective lesson in that contrast and in retriever feedback, and curates it into a bounded playbook. Across four frozen backbones, FINDER improves judged accuracy by 3.7 to 19.2 points, and the same diagnostic shows that its gains repair each backbone's own bottlenecks with far fewer regressions than the baselines and without issuing more searches. Our code is available at https://github.com/larryinx/finder.
