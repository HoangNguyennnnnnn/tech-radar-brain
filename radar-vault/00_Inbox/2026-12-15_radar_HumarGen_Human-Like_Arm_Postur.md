---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17873
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# HumarGen: Human-Like Arm Posture Generation for Long-Horizon Wrist Tracking in Humanoids

> Nguồn: https://arxiv.org/abs/2612.17873 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17873v1 Announce Type: new 
Abstract: A humanoid arm can reach the same wrist pose with different elbow postures. Over an uninterrupted stream of wrist commands, each posture determines which configurations the arm can reach on the next step. HumarGen proposes a seven-joint posture from the past second of joint and wrist motion, corrects its wrist error, and compares it with a second solution computed from the previous command. During training, the complete tracker supplies the histories the predictor will encounter at deployment. Wrist-compatible demonstrations provide posture labels for these histories. Across 77 unseen LaFAN1 recordings, both wrists meet the tolerances of 1 mm and 0.2 degrees on 93.14% of 827,637 commands, compared with 79.70% for the strongest numerical baseline, a midpoint DLS pair that adds a joint-midpoint candidate to damped least squares (DLS) under the same selection rule. Across three training seeds, training on tracker rollouts reduces the mean distance to the demonstrated elbow from 50.23 to 33.08 mm relative to offline training with the same number of updates. In three paired trials on Tiangong, HumarGen averaged 28.40 mm from the demonstrated elbows on commands tracked by both solvers, compared with 67.21 mm for warm-start DLS.
