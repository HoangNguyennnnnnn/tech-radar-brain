---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.20936
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Comparing Transformers and Hybrid Models at the Token Level

> Nguồn: https://arxiv.org/abs/2606.20936 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2606.20936v2 Announce Type: replace 
Abstract: Hybrid language models combine attention and recurrence: recurrent layers theoretically ameliorate pure transformers' state-tracking limitations, and hybrids can empirically outperform pure transformers in loss and downstream evaluations (Waleffe et al., 2024; Merrill et al., 2026). Which data or capabilities drive these gains, and how closely they reflect hybrids' theoretical advantages, remains unclear. We address this using the open-weight Olmo 3 (Olmo et al., 2026) and Olmo Hybrid (Merrill et al., 2026) checkpoints, comparing losses for the matched transformer and hybrid at identical target tokens and prefixes, stratified by natural token tags, copy features, delimiter structure, and controlled synthetic probes. The hybrid lowers loss on most tag families, especially open-class content words, with smaller gains on many closed-class function words. Across prose, code, and markup, its advantage is larger on opening than corresponding closing delimiters and nearly vanishes on repeated $n$-grams. Probes likewise favor the hybrid on pronoun memory and entity tracking, but the transformer on bracket matching requiring closing delimiters. These patterns suggest hybrids' recurrent layers improve predictions using document semantic state, while attention helps predict tokens predictable by $n$-gram copying or syntactic bracket matching. Proof-of-concept filtered evaluations show how token-level decompositions can sharpen pretraining diagnostics for hybrid architectures.
