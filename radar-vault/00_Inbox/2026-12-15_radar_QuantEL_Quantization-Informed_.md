---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17917
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# QuantEL: Quantization-Informed Activation Editing Localization for Hallucination Mitigation in Quantized LLMs

> Nguồn: https://arxiv.org/abs/2612.17917 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17917v1 Announce Type: new 
Abstract: Despite the practical benefits of quantized large language models (LLMs) for resource-constrained deployment, they remain vulnerable to hallucinations due to quantization-induced information loss, posing serious reliability risks in real-world applications. Activation editing provides an effective and efficient solution for mitigating hallucinations. However, existing methods identify editable heads primarily based on probe accuracy, failing to account for quantization-induced degradation and thus struggling to prioritize the repair-critical heads in quantized LLMs. To address these limitations, we propose Quantization-informed Editing Localization (QuantEL) by integrating Degradation-Aware Head Selection (DHS) and Quant-Driven Degradation Compensation (QDC) to promote repair-critical head identification. Specifically, DHS estimates head-wise degradation from the discrepancy between full-precision and quantized probe scores to reassess the head editing value for selection. Subsequently, QDC further refines the estimation by modeling quantization-specific discrepancies from both the activation and weight perspectives. Extensive experiments on TruthfulQA demonstrate the efficacy of QuantEL, achieving up to 26.1\% improvement on the primary True*Info metric with minimal overhead.
