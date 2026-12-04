---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2607.08017
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# GRAPHEVAL: Quantifying Reasoning Uncertainty to Assess Trustworthiness in LLMs

> Nguồn: https://arxiv.org/abs/2607.08017 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2607.08017v2 Announce Type: replace 
Abstract: Unfaithful reasoning undermines the trustworthiness of Large-Language Models. In mission-critical settings where reasoning errors can lead to catastrophic physical, financial, or legal consequences, accuracy without faithfulness is insufficient. Decoding methods such as Self-Consistency (SC) may fail to detect these failures because they evaluate final-answer agreement while ignoring the reasoning that produces it. We therefore investigate whether reasoning uncertainty can be reliably quantified, used to select more faithful answers, and evaluated under adversarial conditions. To address these questions, we introduce GRAPHEVAL, a framework that estimates reasoning uncertainty to assess models' trustworthiness and shift evaluation from final-answer consensus to the semantic and causal consistency of the reasoning that produces it. We propose a novel uncertainty quantification metric based on the Graph Reasoning Coherence Score (GRCS), where lower coherence reflects higher reasoning uncertainty. The resulting uncertainty increases as reasoning faithfulness decreases in 88.9% of evaluated configurations and outperforms SOTA baselines in 77.8% of comparisons, while being, on average, 32.5x faster. For decoding, we introduce Graph Self Consistency (GSC), which accounts for within-answer reasoning uncertainty, ignored by SC, and selects the more logically sound answer in 24.9% more SC-GSC disagreements. Finally, under adversarial ablation, we show that removing GSC-selected paths degrades faithfulness in up to 55% of answers (average: 30.59%), with drops exceeding 50% in some settings.
