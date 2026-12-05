---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05670
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Heard but Not Spoken: Locating and Mitigating the Paralinguistic Bottleneck in Spoken Language Models with Warning-Elicited Preference Training

> Nguồn: https://arxiv.org/abs/2612.05670 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05670v1 Announce Type: new 
Abstract: Spoken language models (SLMs) struggle to produce paralinguistically appropriate responses in speech-to-speech interaction, but the source of these failures remains unclear. We examine three functional requirements in response generation --- perception, decision, and realization --- and find that paralinguistic attributes are linearly decodable from hidden states, but do not consistently guide appropriate response decisions. The Behavior-Warning prompting improves response content more than delivery, while attribute-related separation regarding speech realization diminishes toward the final speech-generation layers and is not reliably strengthened by prompting. We therefore propose Warning-Elicited Direct Preference Optimization, which uses the SLM's own guideline-elicited responses as preference supervision, enabling paralinguistic-aware single-pass generation without extra guidance. Our best variant improves overall win-rates against a fixed reference from 37.0% to 58.1% on SpeechParaling-Bench and from 33.2% to 53.6% on EchoMind, also surpassing its source two-pass prompting condition. Training further improves paralinguistic alignment and late-layer speech-channel separation while preserving general capability on VoiceBench.
