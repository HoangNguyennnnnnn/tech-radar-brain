---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03227
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# VALIGN: A Corpus-to-Behavior Framework for Predicting Multilingual LLM Value Responses

> Nguồn: https://arxiv.org/abs/2612.03227 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03227v1 Announce Type: new 
Abstract: Value benchmarks measure outputs but rarely connect them to pretraining evidence. We introduce VALIGN, a framework that estimates question-conditioned corpus stance through full-corpus lexical counting, reservoir sampling, stance judgment, and multilingual pooling. Pairing six BLOOM checkpoints with ROOTS, we show that measured corpus stance predicts model response distributions beyond question text, raising cross-fitted $R^2$ from 0.389 to 0.619, and beyond a consensus prior elicited from three LLMs, adding $\Delta R^2=0.079$ over both. The pooled corpus-response correlation also rises from 0.602 to 0.688 with scale. A controlled Pythia-410M intervention yields a 2.378 log-odds matched difference-in-differences, and reverse balancers flip as predicted. Human, cross-provider, and question-rewrite audits preserve the association. Crossed corpora, however, predict nearly as well as matched corpora, and the two corpora already agree at 0.742, so this pair cannot test source specificity. Corpus stance thus forecasts value-sensitive behavior on retrievable, stance-bearing questions without certifying provenance. Our code and data are publicly available at https://github.com/KongLongGeFDU/VALIGN.
