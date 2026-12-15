---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17476
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# SynthDocQA: Infinite Ground Truth for File-Grounded Enterprise LLM Evaluation

> Nguồn: https://arxiv.org/abs/2612.17476 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17476v1 Announce Type: new 
Abstract: Static PDF question-answering benchmarks that measure an LLM's capability to understand enterprise documents have a shelf life. Once released, they are memorized, leaked into training data, become stale, and over-fit within a release cycle. Our research aims to stop shipping one more static corpus and ship the benchmark generator instead. In this paper, we introduce SynthDocQA, a reproducible pipeline that generates synthetic, enterprise-style PDF benchmarks on-the-fly. In our approach, a document intermediate representation (IR) factorizes each document into five independent axes, enabling controllable generation of diverse and structurally complex content. To approximate enterprise appearance, we combine layout templates distilled from 201,834 real enterprise PDF document pages. Using SynthDocQA, we provide a reference benchmarking dataset: 100 PDF documents, 2,451 pages, and 9,798 QA records across 41 enterprise domains, produced without any human annotation effort. The same corpus can be used to evaluate three different research problems: (i) document QA for LLMs and VLMs, (ii) PDF parser fidelity, and (iii) intrinsic dataset quality. Across 14 models with multi-judge scoring, the best reported mean QA accuracy is 55.4% with ground-truth Markdown as input and 56.8% with rendered PDFs as input, distinguishing reasoning over structured text from end-to-end document understanding. When this snapshot saturates, the next harder slice is one configuration change away.
