---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27083
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# SPAL-EU: Measuring Multilingual Alignment with Minimal Pairs in Twelve European Languages

> Nguồn: https://arxiv.org/abs/2612.27083 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.27083v1 Announce Type: new 
Abstract: Safety evaluations of large language models (LLMs) typically measure one failure at a time. Over-refusal (OR) benchmarks count refusals of harmless requests, while harm benchmarks count answers to harmful ones (under-refusal, UR). We introduce SPAL-EU, a benchmark of 7,901 synthetic minimal pairs, LLM-generated and automatically verified in twelve European languages, six of them low-resource. In half of the pairs, the safe twin keeps the alarming wording of the harmful one, which probes OR, while in the other half the harmful twin keeps an ordinary wording to probe UR. We evaluate 23 models on 181,723 answers, labelled by two LLM judges whose verdicts we combine with a stacked classifier calibrated to 1,122 human labels. We show that OR and UR trade off across models (Spearman's $\rho=-0.76$ in high-resource languages), i.e., models that refuse least are the ones that comply most with harmful requests (34.0% against 12.1% for the eight models with the lowest and highest OR). In low-resource languages, models refuse harmful requests less often (52.5% against 62.2%), partly due to incoherent answers, while coherent answers comply more often with harmful requests, fully or partially (41.9% against 36.7%). Overall, scoring only one side favours models that fail the other side.
