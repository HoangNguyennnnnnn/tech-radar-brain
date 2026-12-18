---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28075
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Semantic Content Difficulty: Ensemble Disagreement in Ontology-Based Text Categorization

> Nguồn: https://arxiv.org/abs/2612.28075 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28075v1 Announce Type: new 
Abstract: Documents differ in how consistently automated systems map them to a fixed taxonomy. This paper studies that observable variation. We define Semantic Content Difficulty (SCD) as the mean pairwise Jaccard distance between the category sets returned by an ensemble of language models. The score is bounded and accommodates variable-size multi-label outputs. It is not an intrinsic property of a document; it is conditional on the taxonomy, prompt, model ensemble, parsing procedure, and decoding configuration.
We apply SCD to previously generated outputs for 8{,}660 documents, ten language models, and the 698-category IAB Content Taxonomy 2.2. Raw SCD has mean 0.503, median 0.518, standard deviation 0.145, and maximum 0.907. The scores span a broad range, which supports ranking documents by disagreement but does not establish universal easy and hard cutoffs.
A prior manual review of 361 documents in a high-score tail reported two sources of disagreement. Approximately 73 percent were coherent documents with several plausible topics, while approximately 27 percent were structurally degraded by concatenation, preprocessing artifacts, keyword dumps, or poor translation. High disagreement can therefore reflect either semantic breadth or corpus damage. SCD is most useful as a screening variable used with corpus-quality checks, not as a standalone measure of ambiguity or correctness.
