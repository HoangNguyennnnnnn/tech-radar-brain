---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26159
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# LIVoice-Simul Technical Report

> Nguồn: https://arxiv.org/abs/2612.26159 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26159v1 Announce Type: new 
Abstract: We introduce LIVoice-Simul, an open-weight family of end-to-end streaming models for simultaneous speech-to-speech translation. The 0.6B model translates between Chinese and English, and the 4B model supports ten directions across Chinese, English, Japanese, and Korean. Both use a Thinker--Talker architecture with explicit read/write decisions. A gated bridge passes committed text and contextual states to the Talker, and a causal acoustic backend renders speech in the source speaker's voice. A five-stage training curriculum teaches the models to maintain prosody across consecutive commits. At inference time, asynchronous queues coordinate streaming generation, RelayCache bounds the 4B model's cache memory, and an adjustable write threshold controls startup latency without retraining.
A translation can start promptly and still stall mid-phrase. We introduce \textbf{FluentS2STBench}, a benchmark for playback continuity covering 13 subsets of RealSI, ACL~60/60, and FLEURS. Its core metric, the Grammar-Aware Pause Score (GAP), measures excess silence in seconds per 100 non-whitespace characters. GAP allows longer pauses between sentences than within words.
LIVoice-Simul 4B ranks first or second by GAP on 12 of 13 subsets and achieves the lowest GAP in both directions into Korean. It averages 23.17 ASR-BLEU across ten FLEURS directions and ranks first in speaker similarity and prosody preservation on ACL~60/60 English-to-Chinese. On RealSI, the 0.6B model delivers first audio in a median of 1.33~s for English-to-Chinese and 1.38~s for Chinese-to-English.
