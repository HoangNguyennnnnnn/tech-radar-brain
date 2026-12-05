---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.04837
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# A Token Rendering Perspective on Large Language Model Unlearning

> Nguồn: https://arxiv.org/abs/2612.04837 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.04837v1 Announce Type: new 
Abstract: LLM unlearning seeks to remove targeted knowledge without disrupting retained capabilities. We argue that many existing output-based methods control which predictions to suppress without explicitly parameterizing the contextual relations involved in producing them. We therefore introduce a token rendering perspective, which views autoregressive generation as a hierarchical rendering process in which contextual information is transmitted through attention-mediated token relations and progressively rendered into next-token probabilities.
 This perspective provides a common first-order characterization of several representative unlearning objectives as forms of target-token renderability control, highlighting that these objectives do not explicitly parameterize the underlying token relations.
 Based on this view, we propose \textbf{$T^3$-Unlearning}, which freezes the base LLM and explicitly tunes the renderability of token-token relations. We estimate the sensitivity of semantic relations to forget and retain rendering, attenuate forget-sensitive relations, and constrain changes to retain-sensitive ones. Specifically, we parameterize relation transmittance over semantic token clusters and share the relation-depth matrix across attention layers and heads.
 Experiments on TOFU and WMDP across multiple LLMs and forgetting ratios demonstrate that $T^3$-Unlearning achieves competitive forgetting--utility trade-offs under the evaluated settings. Code will be released upon acceptance.
