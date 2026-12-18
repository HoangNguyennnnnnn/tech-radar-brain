---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27932
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Representation Regularization and Human Alignment in Embedding-Based Text Evaluation

> Nguồn: https://arxiv.org/abs/2612.27932 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27932v1 Announce Type: new 
Abstract: Embedding-based text evaluation metrics rely on contextual representations to assess semantic similarity, yet the influence of representation regularization on their alignment with human judgments remains insufficiently understood. This study investigates whether modifying BERT encoder training through different regularization strategies can improve human-aligned summary evaluation. Building on BERTScore, we incorporate regularization terms targeting embedding sparsity, embedding magnitude, and attention statistics, and use the resulting representations to compute evaluation scores. We evaluate the resulting models on two text-generation tasks: summarization and story generation, examining correlations with human judgments across relevance, coherence, and overall quality. The results reveal a task-dependent relationship between representation regularization and human alignment. Sparsity-oriented methods achieve consistently strong correlations across evaluation criteria on summarization, while attention-oriented methods perform best on story generation. These findings suggest that selective embedding representations are particularly beneficial for reference-based summarization evaluation, whereas attention regularization can be more effective in prompt-based story generation evaluation. Overall, the results demonstrate that representation regularization is not merely an optimization choice but an important factor influencing the behavior and human alignment of embedding-based evaluation metrics. They further suggest that human judgments may rely on semantic representations shaped by different textual properties depending on the evaluation task. Consequently, the choice of contextual embedding representation should account for the characteristics and requirements of the text-generation task rather than rely on a single representation objective.
