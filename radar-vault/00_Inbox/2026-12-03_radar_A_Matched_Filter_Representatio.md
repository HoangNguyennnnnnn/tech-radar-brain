---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03108
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# A Matched Filter Representation for Environment-Aware MIMO Channel Estimation

> Nguồn: https://arxiv.org/abs/2612.03108 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03108v1 Announce Type: new 
Abstract: Adaptive MIMO channel estimation can leverage environment-specific expert models, but deploying them requires accurately selecting the correct expert from noisy pilot observations. Existing neural expert-selection methods typically rely on least-squares (LS) pilot inputs, which can severely amplify noise at low signal-to-noise ratios (SNR) due to matrix inversion. In this paper, we propose matched-filter (MF) representation to devise an expert-selection method that bypasses pilot matrix inversion. We analyze the trade-off between LS and MF inputs, showing that MF features do not suffer from inversion-induced noise amplification while retaining structured cross-talk that neural networks can effectively process. Evaluations on standard 3GPP channels show that replacing LS with MF inputs increases expert selection accuracy at -10 dB SNR from 53.2% to 99.8%. When integrated with downstream expert models, MF-based selection reduces channel estimation error by up to 2.58 dB at low SNR, performing nearly as well as an oracle selector using true environment labels.
