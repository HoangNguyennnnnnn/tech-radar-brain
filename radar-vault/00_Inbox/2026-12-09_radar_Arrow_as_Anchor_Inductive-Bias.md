---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.09038
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Arrow as Anchor: Inductive-Bias Guided Reaction Parsing for Chemical Diagrams

> Nguồn: https://arxiv.org/abs/2612.09038 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.09038v1 Announce Type: cross 
Abstract: Chemical reaction diagram parsing converts diagrams in patents and scientific articles into machine-readable structured reactions, enabling large-scale extraction of chemical knowledge. In complex multi-arrow layouts, entity grounding and role assignment require global spatial reasoning, while long structured decoding is susceptible to omissions and mis-groupings. We exploit an arrow-centric inductive bias: reactants, products, and conditions are typically arranged around arrows, whose types also encode reaction semantics. Our $A^3RP$ (Arrow as Anchor Reaction Parsing) first predicts a structured arrow list and then parses reactions conditioned on this explicit intermediate representation. A cascaded curriculum transfers arrow-conditioned parsing from privileged ground-truth arrow prompts to self-predicted arrows, and sequence-level optimization aligns structured outputs with task metrics. Using 1,240 manually annotated diagrams together with rule-generated synthetic layouts, $A^3RP$ achieves strong in-domain accuracy and public cross-dataset transfer, with its largest benefits on diagrams containing diverse arrow semantics and many reactions. The code repository is available at https://github.com/ZroneWu/A3RP-Code.
