---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05442
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# G2GTS: Role-Aware Multimodal Time-Series Forecasting via Sequential Factual Grounding and Predictive Guidance

> Nguồn: https://arxiv.org/abs/2612.05442 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05442v1 Announce Type: new 
Abstract: Recent multimodal approaches have incorporated textual information into time-series forecasting. However, most existing methods either use text as prompts or simply fuse it with time-series representations, implicitly assuming that all textual information is equally informative. We hypothesize that the usefulness of textual information depends on its semantic role and that different narratives should therefore be modeled differently during the forecasting process. Text may be redundant when historical observations are already sufficient, while noisy textual information may even degrade forecasting performance. To address this issue, we propose G2GTS (Grounding-to-Guidance Time-Series forecasting). G2GTS separates textual information into factual (grounding) and predictive (guidance) narratives, and introduces a two-stage sequential fusion framework together with a novel Dual-Narrative Integration (DNI) loss to jointly learn cross-modal alignment and role-conditioned disentanglement. Furthermore, a noise-aware gating mechanism adaptively regulates the predictive guidance signal through contrastive learning with perturbed textual representations. Collectively, these components provide a principled framework for addressing when, what, and how textual information should be incorporated into forecasting. Extensive experiments on the Time-MMD benchmark demonstrate the effectiveness of G2GTS across nine domains and eight forecasting backbones. Code is provided in the supplementary material.
