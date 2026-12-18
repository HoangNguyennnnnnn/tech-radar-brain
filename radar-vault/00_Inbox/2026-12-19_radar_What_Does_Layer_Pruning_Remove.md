---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27951
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# What Does Layer Pruning Remove? Answer Format and Knowledge in Depth-Pruned Language Models

> Nguồn: https://arxiv.org/abs/2612.27951 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27951v1 Announce Type: new 
Abstract: Layer pruning is one of the simplest ways to reduce the inference cost of Large Language Models, but it is usually evaluated with multiple-choice MMLU, in which the model must output the letter of the correct option. We investigate whether the accuracy drop after pruning reflects a loss of information about the answer or a loss of the ability to answer in the letter format. We removed eight-layer blocks from three base models (Qwen3-8B, Mistral-7B, and OLMo-2-7B) and evaluated the same questions in the letter and cloze formats, with controlled prompt variants, linear probes, attention-head ablation, and a short format fine-tuning. The outcome depends on block depth. Removing blocks from the first half of the network drives both the letter format and the probe close to chance. Removing blocks centered between 53% and 76% of the depth drives the letter format to chance, while a linear probe still recovers the correct answer from the representations of the options at the original level, and fine-tuning on 2,000 non-MMLU questions restores 81% to 88% of the original letter accuracy. Ablating 32 final-layer heads, selected on disjoint questions, reduces letter accuracy by up to 34 percentage points without changing cloze accuracy, and probe accuracy predicts which models recover the format ($\rho=0.80$). The letter format thus overestimates the information lost when these blocks are removed.
