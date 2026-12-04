---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.08063
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Holographic Neural PCFG for Unsupervised Parsing

> Nguồn: https://arxiv.org/abs/2607.08063 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2607.08063v2 Announce Type: replace 
Abstract: Unsupervised constituency parsing aims to accurately induce latent tree structures from raw text alone. Recent neural parameterizations of PCFGs like the Neural PCFG family achieve strong performance in both supervised and unsupervised parsing, yet score rules with high-capacity MLPs so that the structure of grammar rules must be learned in MLP weights. We propose Holographic Neural PCFG (Hol-PCFG), which recasts PCFG rule scoring as algebraic relation modeling among grammar-symbol embeddings. Hol-PCFG adapts Holographic Embeddings (Nickel et al., 2016) that scores knowledge-graph triples via circular correlation to the left-child, right-child, and lexical-emission relations over the embeddings on a torus. The non-commutativity of circular correlation provides an asymmetric parent-child interaction with only a d-dimensional relation vector per role, and the torus constraint makes the distance between symbol embeddings reflect the difference between their rule distributions, which contributes to the interpretability of the induced grammar through the embedding space. Hol-PCFG achieves state-of-the-art parsing performance in six languages with 99.94% fewer rule-scoring parameters than the baseline, while being trained more stably. Hol-PCFG can also parse Japanese directly from characters without morphological segmentation, nearly matching morpheme-level performance.
