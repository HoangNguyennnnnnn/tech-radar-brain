---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12206
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Constraining Autoregressive Language Models to Attested Token Transitions with a Corpus-Built Graph

> Nguồn: https://arxiv.org/abs/2612.12206 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12206v1 Announce Type: new 
Abstract: Finite-corpus language modeling offers an opportunity to make local generation constraints explicit rather than learn them entirely through model parameters. We integrate Token-Merged Graphs (TMGs), deterministic transition memories that merge all occurrences of a token and retain attested directed bigrams, into autoregressive language modeling. The integration combines graph-informed embedding initialization, training-time support masking, and a word-piece trie at evaluation and decoding. The WikiText-103 graph occupies 43.4MB and covers 95.8% of shared test transitions, versus 84.3% for WikiText-2; BookCorpus demonstrates sublinear growth at approximately 1.3B-token construction scale. On PTB, WikiText-2, and WikiText-103, 93--136M-parameter models achieve covered-position constrained perplexities of 14.45, 11.61, and 13.57 with low three-seed variation. Three-seed PTB controls favor graph initialization over random and window-1 word2vec in both constrained settings, with an 8.7--13.9% reduction under TMG-only scoring; the constraint also applies after unmasked training. Our coverage-aware evaluation separates position selection from support renormalization on a fixed checkpoint. The resulting interface provides compact, inspectable corpus-specific local control and an empirical protocol for evaluating support-constrained language models.
