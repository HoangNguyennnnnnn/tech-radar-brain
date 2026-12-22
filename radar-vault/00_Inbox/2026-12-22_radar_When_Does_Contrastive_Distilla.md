---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30771
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# When Does Contrastive Distillation Help? Contrastive Learning Strategy and Student Architecture in Dialogue Summarization

> Nguồn: https://arxiv.org/abs/2612.30771 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30771v1 Announce Type: new 
Abstract: Contrastive distillation from large language model teachers has emerged as an effective method for training small language models on dialogue summarization tasks. However, prior work has primarily evaluated this approach on encoder-decoder student models with fixed training resources, leaving its dependencies on training strategy and student architecture largely unexamined. We conduct an empirical investigation of LLM as teacher contrastive distillation along these two axes. First, we evaluate margin based contrastive learning across four resource configurations on BART-Base, applying pairwise Wilcoxon signed rank tests to assess statistical robustness. Second, we extend the comparison to a decoder only student (Qwen2.5-0.5B) under the canonical configuration. Our analysis reveals that the benefit of contrastive learning over standard finetuning is resource dependent: it emerges robustly only under sufficient data and training duration, where contrastive learning trades lexical overlap for semantic quality gains. The architectural extension reveals that the decoder only student exhibits differential sensitivity to contrastive objectives, margin variants achieve competitive performance on coherence, BERTScore, and consistency but do not yield the same broad improvements observed in the encoder-decoder model.
