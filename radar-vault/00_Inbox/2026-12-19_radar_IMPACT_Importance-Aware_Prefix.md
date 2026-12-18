---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28156
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# IMPACT: Importance-Aware Prefix Alignment for Cross-Tokenizer Knowledge Distillation

> Nguồn: https://arxiv.org/abs/2612.28156 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28156v1 Announce Type: new 
Abstract: Knowledge distillation is an effective approach for compressing large language models, but most existing methods assume that teacher and student share the same tokenizer. When tokenizers differ, the same text is segmented differently, making token-level transfer unstable; differences in model depth further complicate intermediate-layer supervision. Existing cross-tokenizer distillation methods have made important progress by aligning output distributions or token sequences, but they still overlook how intermediate representations should be transferred across models. In this work, we propose IMPACT, an importance-aware objective for cross-tokenizer distillation. IMPACT first learns a vocabulary projection, initialized from overlapping vocabulary items, to map teacher representations into the student space. It then identifies informative teacher layers using Block Influence and reweights their supervision accordingly. Finally, it aligns each student token with the teacher's contextual update over the same raw-text interval through boundary-interpolated prefix increment alignment. The resulting objective is architecture-agnostic and can be integrated with existing cross-tokenizer distillation methods. Extensive experiments on instruction-following benchmarks show that IMPACT yields consistent improvements across datasets, teacher-student pairs, enabling more effective distillation for diverse LLM families.
