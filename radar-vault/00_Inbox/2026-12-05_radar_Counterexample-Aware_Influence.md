---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05356
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Counterexample-Aware Influence Routing for Budgeted LLM Reasoning

> Nguồn: https://arxiv.org/abs/2612.05356 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05356v1 Announce Type: new 
Abstract: Test-time reasoning methods usually spend additional computation by sampling more complete solutions or repeatedly rewriting an entire chain of thought. This allocation is wasteful when a small number of intermediate claims dominate the final answer. We introduce CAIR, a test-time algorithm that represents a draft solution as a directed acyclic claim graph, estimates both the probability that each claim is wrong and its downstream influence, and routes a limited verification budget toward claims with the largest expected error reduction per token. Instead of asking a model whether a step "looks correct," CAIR generates a targeted counterexample probe. A failed claim triggers local rollback and regeneration of only its dependent subgraph; a surviving claim receives a Bayesian confidence update. We show that the idealized budget-allocation objective is monotone submodular, giving greedy routing a (1-1/e) approximation under uniform probe costs. A model-free simulation over 20,000 latent-fault graphs supports the mechanism: CAIR recovers 17.4% of initially incorrect output mass, compared with 14.8% for influence-only routing and 12.4% for uncertainty-only routing. Without training, CAIR reaches 76.4% macro-average accuracy with Qwen2.5-14B-Instruct on four reasoning benchmarks, 0.5 points above Graph of Verification while generating 14% fewer tokens, and the gain is consistent across model scales.
