---
type: rss-capture
created: 2026-09-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.11028
published: "Fri, 11 Sep 2026 00:00:00 -0400"
---

# BenchShield: Formal Model-Backed Instrumentation for Reward Integrity in LLM-Agent Evaluation Infrastructure

> Nguồn: https://arxiv.org/abs/2609.11028 · 📅 Fri, 11 Sep 2026 00:00:00 -0400

arXiv:2609.11028v1 Announce Type: cross 
Abstract: LM-agent benchmarks increasingly function as interactive evaluation infrastructure. Agents observe state, call tools, modify workspaces,
 submit artifacts, and receive rewards from outcome procedures. This interactivity makes evaluations vulnerable to reward hacking: an agent
 improves its measured score by exploiting the reward-relevant trajectory instead of solving the intended task. Existing defenses rely largely
 on task-specific patches, prompt instructions, or post-hoc detectors. They do not provide reusable evidence that a concrete run remained
 within its intended evaluation boundary. This paper presents BenchShield, a model-backed instrumentation layer for reward integrity in
 LLM-agent evaluation. BenchShield grounds detection in a finite lifecycle model of an evaluation's reward-relevant events. Within the
 benchmark infrastructure, two complementary analyses operate over this model. A static, phase-aware taint analysis exposes reward-hacking
 paths before a run. Its runtime counterpart uses infrastructure-side evidence to attribute concrete agent use and emit evidence-backed claims.
 We construct BenchShield Trajectories, a human-labeled corpus of 456 adjudicated trajectories from more than 31,000 public agent runs across
 three benchmarks. Compared with an agentic hackability scanner baseline on the same tasks and model, BenchShield improves full-chain recall
 from 23-94% to 77-100%, same-vector coverage from 16-56% to 43-78%, and reduces per-task cost by up to 65%. Its runtime analysis achieves 96%
 accuracy in detecting reward hacking from infrastructure-side evidence.
