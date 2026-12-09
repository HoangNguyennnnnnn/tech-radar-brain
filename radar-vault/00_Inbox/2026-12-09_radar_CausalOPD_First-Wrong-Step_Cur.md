---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.03673
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# CausalOPD: First-Wrong-Step Curriculum Online Process Distillation for Causal Chain Reasoning

> Nguồn: https://arxiv.org/abs/2608.03673 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2608.03673v2 Announce Type: replace 
Abstract: Many critical reasoning tasks, including clinical diagnosis, legal judgment reasoning, and industrial fault diagnosis, share a common structure: a causal attribution is reached through a step-dependent chain in which each stage constrains the next. An early error propagates through the chain, and a correct conclusion reached via invalid reasoning evades outcome-only evaluation. Large language models excel at such multi-step causal reasoning, yet privacy, latency, and controllability requirements motivate distilling them into locally deployable small models. Standard trajectory-imitation methods do not correct process-level errors on the student's own rollout distribution, allowing early-stage mistakes to compound through the causal chain. We propose CausalOPD, a curriculum online process distillation framework for step-dependent causal reasoning. CausalOPD first cold-starts the student with reasoning trajectories from a knowledge-augmented teacher grounded in domain-specific causal rules, entity relationships, and structural constraints. The student then generates on-policy trajectories on training cases; the teacher localizes the first wrong step, the earliest transition that verifiably contradicts the available knowledge constraints. From the verified prefix and localized error, short-horizon reinforcement learning targets the failure rather than re-optimizing the entire response. A causal-stage curriculum progressively advances the training focus from evidence-level through mechanism-level to conclusion-level error repair, following the order in which errors propagate through the causal chain. Across three domains, CausalOPD improves average path correctness by 23.4 percentage points over API-compatible sequence-level OPD and reduces the right-label-wrong-reasoning (RLWR) rate from 15.7% to 4.4%. The 8B students reach 83.16% mean path correctness versus 71.36% for Claude Sonnet 4.6.
