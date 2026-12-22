---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32191
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# PACEM: A Policy-Aware Coverage Expansion Method for Iterative Self-Augmentation of Humanoid Motion Libraries

> Nguồn: https://arxiv.org/abs/2612.32191 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32191v1 Announce Type: new 
Abstract: Iterative self-augmentation aims to expand a humanoid motion library from existing recordings without new capture, yet two challenges complicate selection and evaluation: synthetic motions must be feasible, challenging, and non-redundant to earn practice time, while extra updates on a fixed library alone continue to improve tracking and confound library growth with continued training. We introduce the Policy-Aware Coverage Expansion Method (PACEM) and evaluate it against a matched-budget continuation control on a simulated Unitree G1. PACEM generates a pool of quality-checked retimed and mirrored references. In each round, it screens the pool with the current policy to retain motions that remain trackable across multi-offset rollouts and do not exceed the upper return threshold from the first frame, and ranks candidates by combining tracking difficulty with coverage gain for underrepresented short motion patterns measured by a frozen motion encoder, adding 48,000 frames from 60 distinct recording directories. Across five rounds and two seeds, where each paired control starts from the same checkpoint and receives identical training environment steps and optimization updates on the original library, mean observed tracking return on 136 AMASS clips improves over the preceding round in eight of ten seed-round comparisons, but exceeds the matched control in only three. Both seeds lead in round three yet fall behind in rounds four and five. In round five, each completes one extra AMASS clip but earns lower return on jointly completed clips. This round-three lead and round-five deficit persist on 1,200 stress-test clips under equal recording-directory weighting, showing that at a matched training budget, expansion provides only a temporary advantage over continued training.
