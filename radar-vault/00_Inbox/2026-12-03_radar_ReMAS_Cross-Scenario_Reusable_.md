---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03298
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# ReMAS: Cross-Scenario Reusable Workflow Design for Multi-Agent Systems

> Nguồn: https://arxiv.org/abs/2612.03298 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03298v1 Announce Type: new 
Abstract: Automated multi-agent system (MAS) design is bottlenecked by search-time cost. Existing workflow-search methods repeatedly execute fully specified candidate workflows on validation queries, so \emph{executor}-token consumption dominates the optimization budget. We introduce \textbf{ReMAS}, which restricts the first-stage search to a compact, configuration-agnostic workflow topology shared across an entire task family, and defers all node-level decisions to a scenario-conditioned refinement step. An evolutionary search over topologies expressed in a small domain-specific language is paired with a trace-guided refinement of node roles, prompts, and input-output contracts. Across MMLU-Pro, FullStackBench, SciCode, and MATH Level-5, ReMAS preserves competitive performance while reducing search-time optimization cost. It achieves the highest average accuracy on MMLU-Pro (85.8\%) and MATH Level-5 (92.2\%) and the highest average subproblem accuracy on SciCode (53.2\%), and matches the strongest baseline on FullStackBench (69.0\% vs.\ 69.5\% average pass@1). On FullStackBench, where the largest savings against both workflow-search baselines are observed, ADAS and AFlow consume $3.4\times$ and $2.9\times$ as many optimization tokens as ReMAS, respectively. These results suggest that reusable topology search can amortize automated MAS design across related scenarios without re-running full workflow search.
