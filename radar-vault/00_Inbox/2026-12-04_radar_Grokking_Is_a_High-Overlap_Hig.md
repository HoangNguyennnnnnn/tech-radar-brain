---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03180
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Grokking Is a High-Overlap, High-Capacity Regime of Ordinary Training

> Nguồn: https://arxiv.org/abs/2612.03180 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03180v1 Announce Type: new 
Abstract: In the original modular-arithmetic setting, Grokking is the delayed acquisition of held-out targets after a neural network has interpolated its training set while fitted training behavior is retained. This trajectory has two conditions: dense relational overlap allows ordinary shared-parameter updates to reach held-out targets, and sufficient model capacity allows those targets to be acquired without displacing previously fitted targets. We test this account across a frozen 3x3x3 factorial matrix (27 runs, 30,000 updates each) holding sample count (4,656) and every single-symbol frequency strictly identical across three relational-mixing levels, three Transformer widths (64, 96, 128), and three seeds. All 27 runs reach exact training interpolation. Exact 100-step state replays produce 6,827 upward and 6,829 downward held-out boundary crossings (median positive single-step fraction 0.4987; telescoping error < = 3.81e-6). Reducing relational mixing lowers median final held-out accuracy from 99.98% to 11.90%, delaying or preventing persistent 50% acquisition in all 9/9 matched pairs. Increasing width from 64 to 128 reduces the median training-loss-to-held-out-gain ratio eightfold, from 0.2372 to 0.0295 (7/9 matched pairs), while width-64 models still acquire held-out targets through more frequent capability exchange. Relational overlap therefore determines whether new targets are acquired, and model capacity determines whether old targets are retained. Grokking is the joint high-overlap, sufficient-capacity regime of ordinary training.
