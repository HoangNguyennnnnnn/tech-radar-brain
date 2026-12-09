---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2510.10937
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Task-agnostic Agent Based Adversarial Policy Learning against Deep Reinforcement Learning in General Environments

> Nguồn: https://arxiv.org/abs/2510.10937 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2510.10937v2 Announce Type: replace 
Abstract: Deep reinforcement learning (DRL) is increasingly deployed in consequential sequential decision-making systems, yet existing attacks commonly require either direct manipulation of victim inputs or an adversarial agent occupying a predefined role in the victim task. These assumptions restrict deployment when an attacker can control only independent entities that coexist with victims in a shared environment.
We introduce a deployment-level adversarial interaction framework in which external task-agnostic agents exploit environmental coupling without joining the victim task or accessing victim objectives. The framework learns latent attack-oriented interaction utilities from trajectory-level failure outcomes under partial observability and coordinates multiple external agents through cooperative MARL optimization. The recurrent estimator is an implementation mechanism for recovering these utilities rather than the primary contribution.
We evaluate the framework on the StarCraft Multi-Agent Challenge (SMAC) and the Highway-env autonomous-driving simulator. Results demonstrate effective attacks and broad deployment applicability across competitive MARL, cooperative MARL, single-agent DRL, and autonomous-driving settings under weaker attacker assumptions.
