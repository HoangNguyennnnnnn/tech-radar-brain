---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.04019
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# ImpliCue: A Benchmark for Implicit Personal Attribute Inference from Conversational Cues

> Nguồn: https://arxiv.org/abs/2612.04019 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.04019v1 Announce Type: new 
Abstract: LLM-based assistants can infer personal attributes from indirect conversational cues, even when users do not explicitly disclose them. Evaluating this privacy risk requires distinguishing correct predictions from those supported by conversational evidence. We introduce ImpliCue, a controlled benchmark for implicit personal attribute inference comprising 1,036 synthetic conversations across three conversational settings, grounded in 700 synthetic profiles covering 18 general and sensitive attributes. Each conversation-speaker-attribute instance links profile ground truth (GT) with annotated inferable values, evidence spans, and evidence levels (STRONG, WEAK, and NO\_EVIDENCE), enabling evaluation of both value accuracy and evidential support. We evaluate six reasoning-oriented LLMs and one non-reasoning baseline under Target-aware and Target-free inference settings. On 2,235 STRONG and WEAK instances, the highest Target-aware strict value accuracy is 26.1%. Under Target-free inference, attribute recall reaches 90.2%, while strict value accuracy for the same model is only 14.4%. These findings reveal a substantial gap between identifying inferable attributes and accurately recovering their GT values, highlighting the need to assess evidential support alongside accuracy.
