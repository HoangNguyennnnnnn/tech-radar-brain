---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32087
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# MedBiasBench: Medical Question Benchmark for LLM Bias Estimation

> Nguồn: https://arxiv.org/abs/2612.32087 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32087v1 Announce Type: new 
Abstract: Large language models (LLMs) are rapidly integrated into clinical workflows, but biases inherited from their training data can lead to inequitable medical recommendations. Existing bias evaluations are model-specific or single-axis, and cannot automatically assess newly released LLMs. We introduce MedBiasBench, a medical benchmark for automatically estimating demographic and social bias in LLMs, comprising 261 clinical prompts written by experts across six bias categories (including gender, age, race, disability, occupation, and other). Two clinical experts labeled five responses per prompt from four LLMs as biased, unbiased or inconclusive, yielding 5,220 annotated instances. We frame bias detection as three-way classification and benchmark automated detectors under a leave-one-LLM-out protocol that measures generalization to unseen LLMs. A stacking meta-classifier performs best (macro-F1 0.74), which is enough to detect generic bias trends in unseen LLMs. Applied to GPT-5 and Gemini 2.5 Flash, the automated bias detector yields bias profiles at no additional manual annotation cost. Our benchmark and code is publicly available at https://github.com/raduionescu/MedBiasBench/.
