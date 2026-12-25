---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/researchers-find-static-token-tables-retain-85-of-ffn-routing-gains-in?utm_source=rss
published: "Fri, 25 Dec 2026 05:00:00 GMT"
---

# Researchers find static token tables retain 85% of FFN routing gains in GPT-2 models

> Nguồn: https://digestai.news/story/researchers-find-static-token-tables-retain-85-of-ffn-routing-gains-in?utm_source=rss · 📅 Fri, 25 Dec 2026 05:00:00 GMT

Static token tables retained 85% of FFN routing gains in GPT-2 models on OpenWebText 
Shuffling rows among tokens reduced recovery to 60% but kept group frequency stable 
Tables transferred across seeds and corpora at 51M parameters, indicating reusable patterns 
A team of researchers tested whether a static token table could replicate most of the benefits of feed-forward network (FFN) routing in language models. They extracted a lookup table from a trained router, removed the model weights, and trained a new model using only the fixed table. On OpenWebText, the table retained 85% of the router’s reduction in validation loss compared to a 124M-parameter GPT-2 model at similar compute costs. The study also found that shuffling rows among tokens of equal width and similar frequency reduced recovery to 60%. Even with this change, the groups ran nearly as often as before, but loss increased in all eight paired comparisons at both 51M and 124M parameters. At 51M parameters, the tables transferred successfully across different seeds and corpora, suggesting a reusable pattern of parameter sharing. The researchers note that while the value of this approach may lie in sharing within or across layers, further investigation is needed. 
Sources: arXiv cs.CL
