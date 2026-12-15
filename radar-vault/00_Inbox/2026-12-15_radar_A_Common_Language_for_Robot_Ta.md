---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17623
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# A Common Language for Robot Task Comparison: Similarity Metrics Built on Timed Automata

> Nguồn: https://arxiv.org/abs/2612.17623 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17623v1 Announce Type: new 
Abstract: Checking a rollout against a demonstration, a simulator against the real robot, or one controller against another means comparing two task executions. This comparison relies on success labels, which hide how the executions differ, or on signal distances, whose scale changes with every task. We propose timed automata as a common language for it. Each execution becomes a one-clock timed automaton built from its multimodal signals: locations are the observed task phases, edges are detected events, a clock carries the phase durations, and locations store physical features. Two automata are compared with seven bounded similarity metrics covering state correspondence, labels, timing, physical features, transitions, structure, and a fixed-weight composite, on one scale for every task. Each score is a deterministic computation on the recorded signals that takes milliseconds and needs no video, model query, or learned detector. The scores quantify how tasks differ across simulators, embodiments, and controllers, and similarity to one successful reference verifies task completion. Using only 131 references, we verify 469 real and 2,200 simulated executions from two robots and five simulators, covering manipulators and mobile, legged, aerial, and underwater robots, with over 99% accuracy, ahead of signal baselines and a vision-language judge on held-out executions.
