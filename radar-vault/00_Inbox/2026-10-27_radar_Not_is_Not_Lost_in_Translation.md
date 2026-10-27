---
type: rss-capture
created: 2026-10-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2610.32281
published: "Mon, 26 Oct 2026 00:00:00 -0400"
---

# "Not" is Not Lost in Translation: A Causal Analysis of Negation Representations in Multilingual LLMs

> Nguồn: https://arxiv.org/abs/2610.32281 · 📅 Mon, 26 Oct 2026 00:00:00 -0400

arXiv:2610.32281v1 Announce Type: new 
Abstract: Negation occurs in every language, yet its surface realization differs drastically. Despite this, multilingual large language models (LLMs) translate negation robustly, raising the question of whether they share an underlying representation of negation across languages. We study this question in six open models across English, French, Vietnamese, and Chinese, using causal interventions on a synthetic contrastive dataset and a negation translation dataset derived from FLORES-200. Across models, we find strong evidence that negation representations are causally controllable and largely shared across languages. In particular, we show that a contrastive activation direction extracted from one language can induce or remove negation in the others, and directions extracted from different languages are substantially aligned. We further find that negation is represented in sparse features: a single sparse autoencoder (SAE) feature per model suffices to control polarity across languages, while responding selectively to negated inputs. Finally, both dense and sparse interventions generalize to four additional languages and FLORES-derived sentences. We release data and code to support future work: https://anonymous.4open.science/r/negation-translation/.
