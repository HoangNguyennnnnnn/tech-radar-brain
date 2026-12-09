---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12935
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Syllable-based Tokenization Improves Robustness for Atypical Speech

> Nguồn: https://arxiv.org/abs/2612.12935 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12935v1 Announce Type: new 
Abstract: Subword tokenizers for end-to-end speech recognition are commonly orthographic (i.e., byte-pair- or character-based) and reused across encoder/decoder sizes, while the use of phonologically-grounded (e.g., syllable-based) units and scaling effects remain underexplored. We fine-tune German wav2vec 2.0 encoder-only CTC models on read speech (i.e., Common Voice and Spoken Wikipedia) and evaluate both regular conversational and on six atypical speech corpora. The results suggest that phonological granularity is gated by encoder capacity. At 300M, the standard byte-pair baseline and the best syllable-based tokenizers yield a similar WER; however, at 1B, the syllable-based tokenizers improve while the baseline degrades. Tokenizer vocabulary size does not co-scale: a small vocabulary is optimal at 1B. We frame this as a double dissociation across encoder sizes, and give an inexpensive in-domain predictor of which tokenizers benefit from scale.
