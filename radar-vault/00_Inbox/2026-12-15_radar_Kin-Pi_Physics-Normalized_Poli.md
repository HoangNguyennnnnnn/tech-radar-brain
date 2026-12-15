---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18220
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Kin-$\Pi$: Physics-Normalized Policies for Zero-Shot Humanoid Control

> Nguồn: https://arxiv.org/abs/2612.18220 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18220v1 Announce Type: new 
Abstract: Zero-shot motion tracking across unseen humanoids typically relies on randomly generating thousands of synthetic robots on multi-GPU clusters. Much of this gap comes from ar- bitrary robot-file choices: physical units, floating-base placement, and joint-axis signs. Removing these choices by construction lets one 3.25M-parameter Transformer trained on 40 parametric humans and 6 robots (under 6 hours on one RTX 4070) transfer zero-shot to new humanoids without finetuning. Our policy, Kin- $\Pi$, combines four physics normalizations: automatic pelvis re- rooting, dimensionless Buckingham-$\Pi$ scaling, exact joint-axis sign symmetry, and kinematic-tree attention with random joint locking. We validate zero-shot transfer in MuJoCo on 28 bodies (12--52 active joints): 6 training robots, 9 held-out humans, 4 unseen same-family variants, and 9 unseen-manufacturer robots (16.1--171.7 kg). On the eight standard unseen-manufacturer robots (Unseen-8), Kin-$\Pi$ achieves 89.6% no-fall completion and 73.4% strict pose tracking on our 24-clip suite, while completing 100% of clips on Unitree G1. Scaling training to 1,168 clean clips lifts 100-clip performance on those eight unseen robots to 93.4% no-fall and 80.9% strict tracking, completing all 30 s walking trials. Two hours of noise-and-delay fine-tuning further raises unseen-robot completion under 33.3 ms command delay with noise and pushes by +32.5 percentage points, at a modest clean- tracking cost. Controlled ablations show each normalization prevents a distinct failure mode.
