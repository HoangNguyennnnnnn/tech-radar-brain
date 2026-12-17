---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27016
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Characterizing Paraphrase Inconsistency through Representational Geometry in LLM-Based Clinical Triage

> Nguồn: https://arxiv.org/abs/2612.27016 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.27016v1 Announce Type: new 
Abstract: Large language models (LLMs) can generate inconsistent outputs across meaning-preserving paraphrases of the same input. While this is a known safety risk for clinical applications, much less is understood about how this paraphrase inconsistency is reflected in the models' representation space. We systematically study paraphrase inconsistency by generating 13 meaning-preserving paraphrase types across clinical triage cases and analyzing its representational geometry in four open-weight LLMs. We find that for paraphrases of consistent cases, the label settles well before the last layers. In contrast, for inconsistent cases, it continues to change in the final layers, even among paraphrases that agree with the case's majority label. Geometrically, inconsistent cases sit markedly closer to the class boundary, whereas consistent cases are closer to their class centroid. We find that, for consistent cases, this leaves more margin for paraphrase perturbation, allowing representation movement without causing a label flip. Inconsistency is thus a property of where a case lies relative to the class boundary in the model's representation space.
