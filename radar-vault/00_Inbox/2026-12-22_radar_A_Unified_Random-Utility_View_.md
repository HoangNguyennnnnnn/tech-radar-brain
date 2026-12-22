---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30134
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# A Unified Random-Utility View of Heterogeneity in Direct Preference Optimization

> Nguồn: https://arxiv.org/abs/2612.30134 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30134v1 Announce Type: new 
Abstract: Direct Preference Optimization (DPO) assumes a single comparison scale, although in practice some response pairs are easy to distinguish while others remain ambiguous at similar utility gaps. Recent DPO-like variants increasingly introduce pair-adaptive temperatures, margins, confidence signals, or latent structure to address heterogeneity, yet similar language is often used for methods that model different forms of heterogeneity at different stages of preference modeling. To disentangle these differences, we present a unified random-utility view of heterogeneity in DPO and use it to organize DPO-like methods into a branch-level taxonomy. This taxonomy isolates a statistically distinct DPO-side error-layer branch, comparison-specific observation-scale heterogeneity, in which homoscedastic DPO is semantically misspecified: to match correct preference probabilities, its score must absorb comparison-specific observation scale, converging to a scale-distorted target rather than the latent utility gap itself. Its minimal instantiation is Heteroscedastic Direct Preference Optimization (H-DPO), a heteroscedastic-logit generalization of DPO that preserves the standard utility-gap parameterization while introducing comparison-specific scale in the logit. Under restricted smooth families, the corresponding score-scale decomposition is locally identifiable up to global scaling from binary preference data. Synthetic experiments confirm the predicted score distortion, and real-world benchmarks support the comparison-scale formulation and its preference-discrimination benefits.
