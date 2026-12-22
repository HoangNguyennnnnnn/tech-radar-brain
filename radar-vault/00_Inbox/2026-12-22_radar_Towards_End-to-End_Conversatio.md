---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30247
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Towards End-to-End Conversational Multi-Talker Speech-to-Speech Translation

> Nguồn: https://arxiv.org/abs/2612.30247 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30247v1 Announce Type: new 
Abstract: We present COMUS, an end-to-end conversational multi-talker S2ST framework that jointly models speaker-attributed translation and speaker-consistent speech generation leveraging full conversational context. Built on Qwen3-Omni, COMUS adapts the Thinker to autoregressively predict a single stream of text, speaker-label, and BiCodec speech tokens, replacing the original multi-token speech-generation module. Specifically, given the entire recording, COMUS predicts speaker profile tokens for each speaker alongside semantic tokens tagged with speaker labels, indicating speaker turns within a single autoregressive generation process. To provide the required supervision, we construct SODA-SoulX, comprising approximately 26K hours of paired speaker-consistent conversational speech across English and Chinese. Experiments on real conversational datasets, including AMI and AliMeeting, demonstrate that COMUS achieves speaker-attributed ASR-BLEU of 31.9 and 20.4 for English-to-Chinese and Chinese-to-English translation, respectively, outperforming most of the cascaded baselines. Further evaluations show translation advantages under noise and overlapping speech. Subjective listening tests show consistent advantages of COMUS in speaker similarity, translation accuracy and conversational naturalness over most cascaded baselines.
