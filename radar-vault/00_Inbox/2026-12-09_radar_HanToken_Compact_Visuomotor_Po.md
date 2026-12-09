---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12561
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# HanToken: Compact Visuomotor Policies for Bimanual Dexterous Imitation

> Nguồn: https://arxiv.org/abs/2612.12561 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12561v1 Announce Type: new 
Abstract: In bimanual dexterous imitation, a policy must coordinate dozens of arm and hand joints from limited demonstrations. Pretraining offers additional experience from large real or simulated datasets. We hypothesize that joint motions recurring across fingers, hands, and time can provide shared supervision. We introduce HanToken, a compact visuomotor policy that jointly predicts arm and hand actions. After mirror alignment, one readout predicts target angles for each hand joint over short time blocks. Finger identity and kinematic depth align joints across designs. With its action decoder trained from scratch, HanToken exceeds the mean success reported for pretrained policies on DexJoCo and Bench2Dex. With demonstrations held fixed, short joint trajectories and cross-hand sharing each improve task success on DexJoCo, while encoding joint correspondence helps a single policy control different hand designs on DexJoCo-X. On a real robot, HanToken outperforms the baselines on every task, with the largest gains on bimanual tool use. Project web is https://aus.bot/research/hantoken/
