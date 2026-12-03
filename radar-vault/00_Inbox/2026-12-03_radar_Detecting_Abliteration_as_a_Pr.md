---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02704
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Detecting Abliteration as a Projection of the Base Weights

> Nguồn: https://arxiv.org/abs/2612.02704 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02704v1 Announce Type: new 
Abstract: Abliteration is a cheap and common way to remove refusal behavior from open-weight language models. Since it removes parts of the weight matrix by projection, the difference in base and abliterated weights is a projection of the base weights. Thus, we propose a statistic that detects abliteration by measuring how far this difference is from a projection of the base weights. Evaluated on 72 labeled public derivatives of five base models, it separates all 14 abliterations from all 58 other models, given the base model's weights. The statistic is computed per matrix, so it applies to edits that use a different direction in each layer. On controlled edits of real weights, it also remains effective when several directions are removed, and it detects an abliteration followed by fine-tuning unless the added change is more than about three times the size of the edit.
