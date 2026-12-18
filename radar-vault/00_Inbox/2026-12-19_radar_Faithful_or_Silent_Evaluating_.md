---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28091
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Faithful or Silent? Evaluating Retrieval Design and Abstention Behavior in Medical Retrieval-Augmented Generation

> Nguồn: https://arxiv.org/abs/2612.28091 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28091v1 Announce Type: new 
Abstract: Medical retrieval-augmented generation (RAG) systems answer clinical questions from a trusted corpus; when the corpus does not contain the answer, a safe system abstains, and a dangerous one fabricates. Existing evaluation measures accuracy, which retrieval design barely moves; how the design of the retrieval stack shapes the way a medical RAG system fails has not been systematically measured. We make unanswerability verifiable with a held-out-context construction on PubMedQA: the gold evidence passages of 250 held-out questions are excluded from a 52,101-passage corpus, verified by an automated leak check. We then jointly measure accuracy on 400 answerable questions and false-answer rate on the held-out set across 13 retrieval configurations -- chunking, embeddings, sparse/dense/hybrid retrieval, depth, reranking, gating, and prompt order -- in three model families (25,350 completions). The safe-failure frontier is not flat: within one family, false-answer rate rises from 12.4% (BM25) to 32.8% (strongest dense retriever), and the sparse--dense safety gap is significant in all three families. The same reason-first prompt halves one family's false-answer rate, does nothing in a second, and doubles it in a third. A closed-book control refuses every question, so false answers are retrieval-induced, and a natural-language-inference screen shows they track topical similarity rather than evidential support. Safety interventions must therefore be validated per model family. We release the 244 certified unanswerable questions as a reusable test artifact.
