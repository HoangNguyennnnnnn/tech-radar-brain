---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11810
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Coreference Signals in Pretrained Language Model Attention

> Nguồn: https://arxiv.org/abs/2612.11810 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11810v1 Announce Type: new 
Abstract: Coreference can be read from frozen language models through pooled span representations or through attention between mentions. We ask whether attention adds to span representations, in models with up to 7B parameters. We train mention-ranking probes on hidden states, on the pairwise attention features proposed in prior work (FREGE), and on both. Combining the two gives the best OntoNotes scores with gold mentions in all 18 models (15 decoders from 7 families and 3 encoders); decoder gains over hidden states range from +1.5 to +2.5 CoNLL F1, with positive paired bootstrap intervals throughout. The gain is pair-specific: shuffling attention features across mention pairs removes most of it, and enlarging the hidden-state probe does not close the gap. Attention-only probes are the most accurate on WinoBias in most models (16/18) and, without target-domain calibration, on GAP (18/18); after threshold calibration on GAP they still outperform hidden-state probes (18/18 models), though combined probes only in 8/18. In three models, ablating the 16 heads ranked highest by the attention probe lowers a retrained hidden-state probe by 1.5 to 6.4 F1; the effect exceeds that of random heads from the same layers in two of them.
