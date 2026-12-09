---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12945
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# SORU: Decoupled-Subtraction Unlearning for Text Sequences in Post-Activation Space

> Nguồn: https://arxiv.org/abs/2612.12945 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12945v1 Announce Type: new 
Abstract: Machine unlearning aims to reduce the influence of specified training data on a trained model without retraining it from scratch. In text-sequence unlearning, directly optimizing the forget objective can degrade performance on general tasks, particularly when multiple sequences are processed in a single pass. SORU (Subspace Orthogonal Reorganization Unlearning) is introduced as a parameter-efficient framework that extends Task Arithmetic (TA) from fixed weight-space subtraction to adaptive decoupled subtraction in post-activation space. Specifically, a low-rank memory subspace of the target data is first extracted through LoRA and singular value decomposition. Learnable orthogonal rotations and singular value scaling are then applied to control the direction and intensity of unlearning within this subspace. An in-situ KL divergence constraint is further used to preserve general capability without loading a separate reference model. Experiments on GPT-Neo models with 125M, 1.3B, and 2.7B parameters indicate that SORU reduces Memorization Accuracy and Extraction Likelihood below the adopted thresholds while maintaining performance close to the original model on the evaluated classification, dialogue, and language-modeling benchmarks. Under the same evaluation protocol, SORU remains stable when up to 128 target sequences are forgotten in a single pass. These results suggest that adaptive reorganization of low-rank updates is a promising approach to text-sequence unlearning.
