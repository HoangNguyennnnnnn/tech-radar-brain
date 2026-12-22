---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31887
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Measuring the Edit, Not the Document: Instruction Leakage in the Evaluation of AI Text Editing

> Nguồn: https://arxiv.org/abs/2612.31887 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31887v1 Announce Type: new 
Abstract: When a language model edits a human draft, the finished document mostly reflects the human author; the change between versions is where the editor acted. This makes edit-category prediction a measurement problem: should we represent the document or the edit, and do benchmark scores reflect the requested category or the instruction template used to generate it? We benchmark eight stylometric, lexical, and neural representations on all 273,418 GEN edits, then test template transfer with four representative systems on 47,449 edits sampled across all 980 sources, 30 eligible templates, and 7 categories. Transformation representations improve category prediction by 0.033 to 0.057 macro-F1. Yet the standard source-disjoint evaluation repeats instruction templates across training and test. Holding out templates cuts lexical performance roughly in half and reduces the gap between EDIT-TOKEN and STYLOMETRY-PAIRED from 0.304 to 0.060 macro-F1. Crucially, the lexical transformation gain is unchanged under this shift, and a fine-tuned pair encoder likewise outperforms its final-text counterpart. These results show that standard evaluation overstates the apparent advantage of the evaluated lexical representations, while the edit itself carries category information that transfers beyond the benchmark's prompts. We therefore recommend template-disjoint evaluation for AI-editing benchmarks.
