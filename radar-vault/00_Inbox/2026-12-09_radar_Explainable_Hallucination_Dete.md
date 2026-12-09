---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12952
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Explainable Hallucination Detection for Critical Token Identification Based on Log-probs

> Nguồn: https://arxiv.org/abs/2612.12952 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12952v1 Announce Type: new 
Abstract: Hallucination scores for Large Language Model (LLM) outputs indicate whether a response is likely hallucinated, but do not explain why, i.e., a scalar score provides no insight into which tokens in the response drove that judgement. Prior work for hallucination detection used generation-time log-probabilities and evaluated feature importance only in aggregate, across an entire dataset. In our work, we show that hallucination assessment for an individual LLM response can be explained at the level of its own tokens, and the critical tokens that have primarily contributed to the hallucination decision can be identified. We identify such tokens by training a recurrent network to predict hallucination using generation-time log-probability features, and then we apply SHAP and LIME to the trained network to obtain instance-level, token-level explainability attributions for individual responses. These explanations reveal the specific words (critical tokens) whose log-probability patterns drive the classifier's hallucination decision, and for single-word errors they coincide with the annotated hallucinated words, offering a systematic way to identify which tokens contributed most critically to a given LLM response. Our experimental results show that explanation of hallucination predictions is achievable at the level of individual tokens for hallucinations with annotated spans, without access to model internals or repeated inference.
