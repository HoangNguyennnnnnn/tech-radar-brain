---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05180
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Placement Matters: Retention-Aware Frequency-Support Windows for Fourier-Domain Parameter-Efficient Fine-Tuning

> Nguồn: https://arxiv.org/abs/2612.05180 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05180v1 Announce Type: new 
Abstract: Parameter-efficient fine-tuning adapts a pretrained model to a new task while keeping its weights frozen, but the adapted model can still lose behavior it had on its pretraining distribution. Fourier-domain adapters such as FourierFT learn a small set of discrete Fourier transform (DFT) coefficients and reconstruct the weight update with an inverse 2-D DFT. They usually choose the learnable frequency locations uniformly at random over the whole frequency grid, or bias them using downstream accuracy alone. We ask a narrower question: at a fixed coefficient budget, does where the learnable coefficients are allowed to live affect how much pretrained behavior is degraded? We restrict the learnable coefficients to a frequency-support window, defined as a Cartesian product of circularly wrapped intervals around a configurable center frequency, and sample a fixed number of coordinates from it with a stored per-layer seed. On RoBERTa-base adapted to SST-2 (294,912 adapter parameters, five paired seeds), each of four windows centered away from zero frequency lowered the increase in pseudo-negative-log-likelihood on a fixed WikiText-2 probe by 12.4-14.7% relative to the zero-centered window. All five seeds favored the shifted window in every comparison (paired t = 4.07-11.03, df = 4; each comparison statistically significant). SST-2 accuracy stayed between 93.26% and 93.90%. The effect was a step-down followed by a plateau rather than a monotonic trend, and a RoBERTa-large run showed no statistically significant placement effect under the tested settings. We also describe a retention-aware procedure for selecting a placement, an optional load-time check that can reject adapters whose stored frequency coordinates do not match, and extensions that move the window during training.
