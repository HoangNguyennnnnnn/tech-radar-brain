---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31527
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Advances in Visual Document Retrieval: Architectures, Benchmarks, and Challenges

> Nguồn: https://arxiv.org/abs/2612.31527 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31527v1 Announce Type: new 
Abstract: Visually rich documents, such as annual reports or scientific papers, encode meaning not only in text, but also in layout, tables, and figures, whose information is not completely extracted with OCR (Optical Character Recognition) inclusive pipelines. Traditional retrieval pipelines that depend on OCR, layout detection, and text chunking are inherently lossy, discarding or distorting exactly the visual evidence that users need. This book chapter discusses the emerging field of Visual Document Retrieval (VDR), which bypasses OCR entirely by embedding document page images directly through vision-language models. We trace the progression from text embeddings through layout-aware models (LayoutLM), contrastive vision-language alignment (CLIP), OCR-free document understanding (Donut), and few-shot multimodal reasoning (Flamingo). We then present a detailed analysis of three architectural approaches that define the current design space. Multi-vector late interaction (ColPali and derivatives) retains per-patch embeddings for fine-grained matching. Dense single-vector embedding (DSE family) compresses each page into a single vector, and unified dual-mode retrieval (jina-embeddings-v4) supports both from a single model. We compare these models on the different benchmarks. We identify persistent challenges, including limited sub-page grounding, multilingual degradation, and a significant gap between visual and textual reranking effectiveness. We conclude by surveying six research frontiers likely to shape the next generation of visual document retrieval.
