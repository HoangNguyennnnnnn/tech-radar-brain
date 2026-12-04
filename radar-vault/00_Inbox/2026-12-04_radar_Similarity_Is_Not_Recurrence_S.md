---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05201
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Similarity Is Not Recurrence: Self-Normalized Occupancy Routing for Continual Offline Navigation

> Nguồn: https://arxiv.org/abs/2612.05201 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05201v1 Announce Type: new 
Abstract: Continual offline reinforcement learning needs to address whether an incoming dataset should reuse protected policy capacity or receive a new allocation, without online interaction or trajectory replay. Behavioral affinity can guide this decision, but a shared similarity scale often conflates transferable behavior with task recurrence. In this paper, we introduce self-normalized Occupancy Routing (OccRoute), a parameter-free boundary rule that compares where demonstrations travel against their task-internal coverage variation. The router keeps only compact spatial statistics and retains no trajectories, yet it recovers exact maze partitions across three standard full-batch navigation streams while allocating fewer policy copies than per-task expansion and outperforming adapted behavioral affinity criteria on partition recovery. Allocation and matched-copy controls separate the protection provided by copy diversity from the gain of recurrence-aware routing on occurrence-disjoint data, while a 25-task stream separates policy-copy scaling from per-occurrence mask growth in the protected backend. Together, these results establish occupancy routing as a lightweight recurrence statistic and clarify the coverage and backend conditions required for reliable long-horizon reuse.
