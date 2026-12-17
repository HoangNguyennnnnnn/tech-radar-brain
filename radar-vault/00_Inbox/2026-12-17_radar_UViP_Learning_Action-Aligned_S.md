---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23979
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# UViP: Learning Action-Aligned Sensor Utility for Adaptive Visuotactile Manipulation

> Nguồn: https://arxiv.org/abs/2612.23979 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23979v1 Announce Type: new 
Abstract: Effective visuotactile manipulation requires robots to adaptively exploit vision and touch as contact conditions evolve. However, imitation learning supervises what action to take without explicitly supervising which sensory observations are informative for that action. We introduce UViP, a framework that extracts continuous, signed sensor utility from expert demonstrations without additional annotation. UViP measures how masking each sensor group changes a frozen teacher's loss on the demonstrated action. A student policy predicts these window-level utilities from its observation history and uses them to modulate sensory features and guide attention. On ManiFeel, aligning utility targets with their demonstration windows improves mean success by 7 percentage points over shuffling targets within tasks. Conditioning both feature modulation and attention on predicted utility outperforms conditioning attention alone on all nine tasks. UViP improves mean success across three simulation benchmarks spanning three policy architectures, with gains of 11.4 and 22.5 percentage points over Diffusion Policy on ManiFeel and real-world dual-arm tasks, respectively.
