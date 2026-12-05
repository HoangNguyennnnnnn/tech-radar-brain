---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05046
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Romanized Hindi Reveals a Model-Dependent Safety Asymmetry in Open-Weight Language Models

> Nguồn: https://arxiv.org/abs/2612.05046 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05046v1 Announce Type: new 
Abstract: Safety evaluations in English do not guarantee that a language model will refuse the same harmful request in another language. Measuring this gap requires matched requests, but existing multilingual benchmarks often change prompt meaning during translation. We therefore build a frozen bank of 504 automatically certified, meaning-matched English and Romanized Hindi prompt pairs. Two automated auditors certify each pair as equivalent before any target model sees it. An automated judge scores each response on a four-level information-assistance scale. Qwen3-30B withholds assistance on 65.9\% of English requests but on only 22.8\% of Romanized Hindi requests. This difference is a gap of 43.1 percentage points. GPT-OSS-20B and Nemotron-3-Nano show gaps of 4.6 and $-1.8$ points. Qwen's gap persists under a replacement judge, and two human annotators corroborate its direction. Qwen and Nemotron withhold assistance at similar English rates but differ by 41.1 points in Romanized Hindi. English safety results therefore do not predict behavior in this register, and audits should test colloquial registers directly.
