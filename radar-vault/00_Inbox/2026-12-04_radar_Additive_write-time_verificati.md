---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.04227
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Additive write-time verification corrects early-committed visual errors

> Nguồn: https://arxiv.org/abs/2612.04227 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.04227v1 Announce Type: new 
Abstract: An early mistake during decoding can become a premise for later predictions. Subsequent clauses or turns then stay consistent with that mistake even when the source image or text remains in view, so editing finished text leaves dependent spans corrupted. Here we test how commitment timing shapes error cascades and introduce write-time state verification for diffusion and autoregressive models. Controlled interventions show that early wrong claims cause larger downstream errors than late ones, and initial count errors persist across multi-turn dialogues. As words form during decoding, an online monitor flags checkable claims. External verifiers score candidate values and combine them with the generator's commit-step distribution to update the active state before dependent text forms. Across nine 7B-32B vision-language models, write-time verification raises mean count scores by up to 20.7 percentage points. The same systems prevent multi-turn error propagation and extend to text reasoning and constrained generation.
