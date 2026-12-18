---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28008
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Provenance Verification for Vision-Language Models Robust to Downstream Adaptation

> Nguồn: https://arxiv.org/abs/2612.28008 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28008v1 Announce Type: new 
Abstract: The widespread adoption of open-source vision-language models (VLMs) accelerates technological innovation while introducing significant risks of unlicensed reuse. Malicious users fine-tune publicly released base models and deploy them as black-box API services in commercial applications, deliberately obscuring their provenance. To mitigate this emerging copyright infringement risk, this paper proposes a novel trigger-based provenance verification method for VLMs. To address the constraints imposed by black-box access, the proposed method constructs triggers for predefined responses through joint optimization of linguistic and visual prompts without modifying any parameters of the target base model. This parameter-independent design is inherently compatible with black-box access and exhibits inherent robustness against parameter variations induced by downstream model adaptation. To further enhance robustness to downstream modifications, we incorporate adversarial training with a forgetting loss function that explicitly penalizes the surrogate model for retaining previously optimized trigger prompts. In addition, we design a search strategy for initializing the trigger optimization process, achieving an optimal trade-off between trigger effectiveness and false-positive responses on unrelated models. Extensive experimental results demonstrate that our method fully leverages VLMs' multimodal input capabilities to maximize trigger effectiveness, while enhanced adversarial training improves robustness to downstream adaptation.
