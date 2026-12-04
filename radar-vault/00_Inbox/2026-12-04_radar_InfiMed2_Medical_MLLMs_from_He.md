---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.34798
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# InfiMed2: Medical MLLMs from Heterogeneous Evidence and Stability-Aware Explanatory Supervision

> Nguồn: https://arxiv.org/abs/2609.34798 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2609.34798v3 Announce Type: replace 
Abstract: Medical multimodal large language models (MLLMs) need both diverse medical evidence and supervision that connects visual findings to medical knowledge. Continued pretraining (CPT) must combine sources whose useful evidence can be obscured by extraction errors, missing figure context, or web noise. In supervised fine-tuning (SFT), short visual question answering (VQA) targets specify the answer but rarely explain which findings support it. To address these problems, we organize medical e-books, biomedical literature, and medical webpages through source-specific curation and combine them with general replay in a 55.68B-token corpus for approximately 55B tokens of warmup-stable CPT. For SFT, stability-aware response regeneration routes questions by reference-answer recovery and uses answer-masked reconstruction with correctness-constrained selection to build explanatory targets. Across five medical multimodal benchmarks, InfiMed2-4B reaches 66.73% mean accuracy after reinforcement learning with verifiable rewards (RLVR), surpassing Qwen3.5-9B. InfiMed2-27B reaches 73.72%, the highest mean among the evaluated open-weight models. Our methods for organizing evidence and constructing explanatory supervision, together with the resulting InfiMed2 models, provide a foundation for studying how medical MLLMs learn from visual evidence and use it to explain their answers.
