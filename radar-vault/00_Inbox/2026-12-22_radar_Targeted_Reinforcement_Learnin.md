---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29497
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Targeted Reinforcement Learning via Agentic Programmatic Exploration

> Nguồn: https://arxiv.org/abs/2612.29497 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29497v1 Announce Type: new 
Abstract: Long-horizon robot tasks demand diverse skills. Equipping LLM-based coding agents with deep reinforcement learning (RL) could enable hybrid skill libraries that combine modular programs with end-to-end learned policies. However, we observe that agents can overestimate the effectiveness and necessity of RL, invoking it prematurely for overly difficult or trivial tasks, resulting in prolonged training. We present EdgeRunner, an agentic system that uses programmatic exploration to inform task decomposition and RL allocation. Our key insight is that synthesizing and testing programmatic skills reveals task structure that helps agents revise their initial judgments before committing to RL. EdgeRunner first constructs a graph of candidate sub-MDPs through programmatic exploration. If no complete solution emerges within budget, the agent ranks unresolved gaps and generates RL training environments to learn end-to-end bridge policies. The resulting skills are composed to execute the full task. We evaluate EdgeRunner on two simulated tasks across a tabletop arm and a Unitree G1 humanoid, where it achieves performance comparable to or better than that achieved by a human expert. Our experiments show that programmatic exploration guides agents toward targeted RL subproblems. We further demonstrate sim-to-real transfer of the learned skills in a long-horizon whole-body loco-manipulation task.
