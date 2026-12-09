---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11790
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Scaling Quadruped World Models: A 120-Million-Parameter Predictive Model of the Unitree Go2

> Nguồn: https://arxiv.org/abs/2612.11790 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11790v1 Announce Type: new 
Abstract: How do model size and training exposure affect a quadruped world model's ability to forecast motion from joint commands? We train five recurrent predictors of the Unitree Go2, spanning 8--120 million per-step parameters and four budgets of 0.36--2.88 billion sampled transitions. All 20 checkpoints forecast 30 proprioceptive channels on the same 24,576 held-out simulation windows, given the recorded commands and terrain scans. With size $n$ in units of 30M parameters and exposure $d$ in billions of transitions, three-second normalized error follows $0.202 + 0.00775 n^{-0.863} + 0.229 d^{-0.246}$ over this grid. Withholding the final exposure doubling gives a mean relative prediction discrepancy of 2.9%, compared with 7.4% for carrying forward the preceding scores. The final doubling reduces error at 120M from 0.401 to 0.364. Removing the scan yields a 119.7M-parameter model that can forecast from proprioception and commands alone. Updating its input projection improves one-second error on held-out flat ground from 0.831 to 0.613. At three seconds the corresponding errors are 0.948 and 1.009. We then replay the joint targets recorded on one physical Go2. Across nine stock-controller traces, the 8M and 120M adapted models achieve joint-angle errors of 0.057 and 0.064 rad, respectively, compared with 0.059 rad for MuJoCo with recorded gains. On the four 0.5 m/s trials the ordering changes to 0.051, 0.046 and 0.073 rad. The sweep quantifies scaling under recorded terrain information; the physical trials measure how sensor-only forecasts transfer under specific controller commands.
