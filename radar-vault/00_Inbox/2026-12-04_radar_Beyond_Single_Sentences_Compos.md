---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03217
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Beyond Single Sentences: Composed Image Retrieval with Long-Form Modification Texts

> Nguồn: https://arxiv.org/abs/2612.03217 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03217v1 Announce Type: new 
Abstract: Existing Composed Image Retrieval (CIR) datasets rely on short, single-sentence modification texts. Such texts are often ambiguous and provide insufficient descriptions of compound visual changes, resulting in limited supervision for learning fine-grained image-text composition. To address this limitation, we introduce L-CIRR, a new benchmark built on CIRR that provides long, detailed modification texts for each image pair. We further propose PACE (Progressive text Accumulation for Composed image rEtrieval), a retrieval framework designed to effectively exploit this richer supervision through two key components. First, progressive text accumulation, which incrementally integrates textual information sentence by sentence, constructs increasingly discriminative query representations. Second, multi-step hard negative mining exploits the intermediate embeddings from each accumulation step to mine hard negatives, facilitating more effective representation learning throughout training. Extensive experiments demonstrate that PACE, trained with the fine-grained supervision of L-CIRR, consistently outperforms existing methods on both fine-grained and general-purpose retrieval benchmarks while remaining robust to substantial variations in modification text length. The code and dataset are available at https://junyeong825.github.io/PACE.
