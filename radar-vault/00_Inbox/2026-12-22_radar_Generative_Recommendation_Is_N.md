---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29693
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Generative Recommendation Is Not Language Processing: Decoupling Item Sequences from Discrete Tokens in Generative Retrieval

> Nguồn: https://arxiv.org/abs/2612.29693 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29693v1 Announce Type: new 
Abstract: Generative retrieval (GR) quantizes items into discrete Semantic IDs (SIDs) and autoregressively decodes targets without nearest neighbor search. Echoing LLMs, prevailing GR frameworks flatten an $N$-item sequence into $N \times L$ tokens for $L$ SID layers, imposing quantization loss and additional computational costs ($O(N^2L^2)$ for attention and $O(NL)$ for linear layers). Although seminal GR literature implicitly assumes that user history must be tokenized into SIDs to predict SID targets, this input discretization is not necessary. Sequential embedding-based retrieval (Seq-EBR, e.g., SASRec, HSTU) can be trained generatively, but it neither discretizes items nor suffers from these issues. We present a core equivalence between GR and Sequential EBR, and based on this insight, we propose Continuous Representations with Isolated Semantic-ID Prediction (CRISP). CRISP aims to decouple item sequence modeling from discrete SID generation to leverage the strengths of both GR and Seq-EBR. To do this, CRISP introduces span-isolated attention, a hierarchical history pointer (HHP), and an SID output head such that inference only sees a compact item embedding sequence, retains ANN-free generative retrieval ability, and benefits from in-context learning like LLMs. Experiments demonstrate that CRISP achieves SOTA performance, on average +33.8% Recall@32 on RecIF-Bench alongside a $>4\times$ inference speedup and +9.6% HR@10 on Amazon over OneRec.
