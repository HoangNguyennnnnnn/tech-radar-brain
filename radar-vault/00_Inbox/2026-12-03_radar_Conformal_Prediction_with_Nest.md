---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02928
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Conformal Prediction with Nested Modality Masks

> Nguồn: https://arxiv.org/abs/2612.02928 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02928v1 Announce Type: new 
Abstract: Multimodal classifiers with incomplete inputs need prediction sets that are valid conditionally on which modalities are present. Mondrian calibration by modality-presence mask provides this but splits the calibration data across exponentially many masks, leaving rare masks with unstable or trivial thresholds. We study calibration that pools scores across masks ordered by inclusion of their observed modalities. If removing modalities never lowers the conformity-score quantile at the target level, a condition we call quantile dominance, then calibrating a mask on scores pooled from masks with fewer modalities is training-conditionally valid for every mask simultaneously with no assumption on the missingness mechanism; when the condition fails, the coverage loss is bounded by a one-sided discrepancy between the relevant quantiles. A data-driven pooling set, chosen without sample splitting, satisfies an oracle inequality and is never worse than mask-wise calibration. A minimax lower bound shows that per-mask sharpness over the dominance class is still governed by the calibration points carrying the exact mask, so dominance makes validity cheap while sharpness is attainable only adaptively. In synthetic experiments the bounds held in every setting, and under label-dependent missingness that preserves dominance, methods that re-mask calibration points under-covered while nested pooling remained valid. On three multimodal benchmarks with an evidential score, the condition held on two datasets once the score included a vacuity term; with this score, nested pooling kept per-mask coverage valid across calibration samples on all three datasets, unlike every method with an averaged or group-level guarantee, at the cost of larger prediction sets.
