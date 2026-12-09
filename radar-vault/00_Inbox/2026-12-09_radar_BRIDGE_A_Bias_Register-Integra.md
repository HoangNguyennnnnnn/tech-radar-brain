---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12091
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# BRIDGE: A Bias Register-Integrated Dataset for Generalized Evaluation of LLM Bias Detection

> Nguồn: https://arxiv.org/abs/2612.12091 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12091v1 Announce Type: new 
Abstract: Large Language Models (LLMs) are increasingly being used to identify discriminatory or harmful language in institutional settings, where text is often formal, legalistic, and policy-oriented. However, existing bias evaluation frameworks for LLMs largely rely on informal, synthetic, crowd-sourced or social-media-style text, creating a structural mismatch between benchmark registers and deployment registers. Across formal and informal registers, we observe a systematic failure mode, which we call the Register Polarity Flip (RPF): eight evaluated LLMs under-detect harmful bias in formal text while over-flagging neutral informal text as harmful, with consistent directionality across models. To study this failure mode, we introduce BRIDGE (Bias Register-Integrated Dataset for Generalized Evaluation), a 19,420-sentence benchmark spanning US institutional text and informal social media text under a unified three-way taxonomy of harmful, harmless, and antibias content assembled from seven open-source corpora spanning 150 years of discourse. We also introduce GRDC, a five-metric diagnostic suite for group-conditional bias evaluation, capturing recall divergence, directional consistency, polarity flips, confusion drift, and capability-conditional drift. The RPF pattern replicates when we measure on an independent external dataset (BABE + Measuring Hate Speech). Because source, era, topic, and genre are correlated in the BRIDGE benchmark, we conduct a bidirectional matched-pair control (Paired Register Effect: PRE) varying the register, which shows that the same register polarity direction persists. These findings show that current bias benchmarks can misrepresent model reliability for formal-text bias detection and motivate register-aware evaluation protocols that report stratified performance across deployment-relevant registers before LLMs are used in institutional auditing workflows.
