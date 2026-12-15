---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18339
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# EventBound-Lit: What Do Narrative Transition Scores Measure?

> Nguồn: https://arxiv.org/abs/2612.18339 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18339v1 Announce Type: new 
Abstract: Prior work links language-model (LM) surprise signals to human event segmentation of narratives, often as evidence that LMs track narrative structure. We ask what such scores measure. EventBound-Lit derives typed labels for 1,301 sentence gaps in 60 public-domain literary passages from LitBank's expert event and entity spans: an event-onset proxy, character, location, and entity shifts, and their broad union. In a blind audit, two independent readers marked boundaries at 21% of onset gaps and at 2-3% of gaps without an annotated event. We score 33 open-weight LMs with surprisal, KL update, and hidden-state change, and prompt four instruction-tuned models for Yes/No judgments. Signals are selected on development passages and compared on held-out ones with a classifier that sees only local surface form. On the broad union, this classifier ranks transitions more than twice as well as the selected LM score, and regressing the score on surface features roughly halves it. Event onset is hard for every scalar score, even with the whole event in view; a trained probe of hidden states ranks onsets above fixed KL but below surface form. Typed targets with surface controls separate what a score detects from how transitions are worded.
