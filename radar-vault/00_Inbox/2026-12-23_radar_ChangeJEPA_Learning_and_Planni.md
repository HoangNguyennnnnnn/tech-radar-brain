---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32781
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ChangeJEPA: Learning and Planning in the Space of Changes

> Nguồn: https://arxiv.org/abs/2612.32781 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32781v1 Announce Type: new 
Abstract: A world model for planning should focus its predictive capacity on the changes that determine whether an agent reaches its goal. Joint-embedding predictive architectures (JEPAs) abstract away pixel-level detail, yet predicting future embeddings can still reward a model for reproducing static scene features that do little to distinguish the outcomes of different actions. We theoretically show that, for a class of geometric planning tasks, predicting task-relevant changes alone is sufficient to recover the same plan rankings and optimal decisions as predicting full future states. Building on this result, we introduce ChangeJEPA, a world model that learns and plans in the same space of geometric changes. During training, ChangeJEPA uses visual observations and action sequences to predict only cumulative changes in position, angle, and apparent scale measured directly from RGB trajectories. At planning time, ChangeJEPA measures the desired change between the current and goal images and ranks candidate action sequences by how closely their predicted effects match that change. With just two to six predicted scalars per horizon, ChangeJEPA achieves 90.61\% mean success across TwoRoom, PushT, Reacher, and Cube. Code will be publicly available at https://github.com/1e12Leon/ChangeJEPA
