---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19732
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Yimao: Goal-Centered Agents for Long-Horizon Tasks in Open Environments

> Nguồn: https://arxiv.org/abs/2612.19732 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19732v1 Announce Type: new 
Abstract: Autonomous LLM agents working over hours or days in open environments remain prone to goal drift and false completion. Inspired by how humans keep complex work anchored to active goals, we introduce Yimao, a goal-centered agent framework that separates persistent goal control from local execution. Yimao pairs an external dynamic goal tree with a two-way Goal-Action loop: Action isolates noisy tool execution and returns structured environment feedback, while Goal keeps the root goal unchanged, fixes failed paths, and handles side tasks with clear return points to automatically resume paused tasks. To prevent early stopping, finishing a subgoal requires verified tool receipts and a Goal-level review, while finishing the root goal runs an extra read-only check on the live environment. Across five interactive benchmarks -- AppWorld, Terminal-Bench 2.0, BALROG, Vending-Bench, and MUD -- Yimao consistently outperforms strong single-context and multi-agent baselines, lifting strict AppWorld scenario completion to 85.6%, reaching 56.2% on Terminal-Bench 2.0, and sustaining 88.9 net active hours in MUD with zero human rescues. Controlled ablations confirm that the Goal layer drives these gains across horizons. Our code is publicly available at https://github.com/vnet-swarmlab/yimao.
