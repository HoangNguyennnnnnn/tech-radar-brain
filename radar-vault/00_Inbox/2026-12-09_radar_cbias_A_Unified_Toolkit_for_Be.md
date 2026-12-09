---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12661
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# cbias: A Unified Toolkit for Benchmarking Contextual Biasing in ASR

> Nguồn: https://arxiv.org/abs/2612.12661 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12661v1 Announce Type: new 
Abstract: In this paper, we propose cbias, an open-source toolkit for reproducible comparison of contextual biasing (CB) methods in automatic speech recognition (ASR). CB improves the recognition of context-specific words using a keyword list. However, existing CB methods are difficult to compare because studies differ in base ASR models, keyword lists, datasets, and evaluation metrics. To address this issue, cbias implements seven representative CB methods spanning four categories, with six methods supported on Whisper-large-v3 and five on Parakeet-CTC-0.6B. We evaluate these methods on LibriSpeech and Contextual Earnings-22 using shared keyword lists and common evaluation metrics. Our experiments reveal that the effectiveness of CB methods depends on the base ASR model, domain, and keyword list size. Methods that work well on LibriSpeech do not necessarily perform well on real-world earnings calls, and improvements in keyword recognition can come at the cost of substantial degradation in non-keyword recognition. Among the evaluated methods, LM shallow fusion consistently improves both overall and biased word error rates across the two ASR models and datasets. cbias also provides a unified API that enables researchers to evaluate new CB methods under the same conditions.
