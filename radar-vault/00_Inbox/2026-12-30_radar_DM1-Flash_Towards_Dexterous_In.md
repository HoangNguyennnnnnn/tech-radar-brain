---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.44337
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# DM1-Flash: Towards Dexterous Intelligence

> Nguồn: https://arxiv.org/abs/2612.44337 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.44337v1 Announce Type: new 
Abstract: Open-world manipulation requires dexterous intelligence, the ability to integrate reasoning with precise motor control. We introduce DM1-Flash, a lightweight 5B-parameter robot foundation model that unifies both capabilities within a single policy. DM1-Flash combines text recognition, logical reasoning, and task planning with precise manipulation and closed-loop error correction. We pretrain DM1-Flash on over one million hours of embodied data and large-scale multimodal corpora, explicitly supervising the reasoning behind demonstrated actions. We align action plans with continuous movements and use a unified action representation across robot embodiments. We then refine the policy through online learning on over 1,500 simulated tasks.
Across 178 real-world manipulation tasks, DM1-Flash achieves a zero-shot success rate of 62.92%, outperforming DM0.5 (24.16%) and Skydive (34.27%) while approaching GPT-6.3 Astra (74.16%). It completes tasks in 64s on average, substantially faster than Skydive (265s) and GPT-6.3 Astra (1,028s). Across eight robot configurations, its mean zero-shot success rate exceeds that of DM0.5 by more than 30 percentage points. The same model demonstrates strong visual understanding across 13 vision--language benchmarks and achieves competitive results on RoboChallenge Zero, LIBERO-PRO, RoboLab, and RoboDojo-Sim without benchmark-specific fine-tuning. After fine-tuning for humanoid mobile manipulation, DM1-Flash sets a new state of the art on LocoManiLab.
We release the model weights and inference code at https://github.com/dexmal/opendm .
