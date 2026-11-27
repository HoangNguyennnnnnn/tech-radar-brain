---
type: rss-capture
created: 2026-11-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.33571
published: "Thu, 26 Nov 2026 00:00:00 -0500"
---

# Trigger-Invariant Contrastive Unlearning for Backdoor Removal

> Nguồn: https://arxiv.org/abs/2611.33571 · 📅 Thu, 26 Nov 2026 00:00:00 -0500

arXiv:2611.33571v1 Announce Type: new 
Abstract: Backdoor attacks pose a severe threat to modern NLP models by embedding hidden triggers that induce malicious behavior at inference time. Recent unlearning methods such as gradient ascent (GA) attempt to remove backdoors by maximizing the loss on poisoned samples; however, these methods can suffer from a critical limitation: they may shift the trigger's influence to other classes rather than eliminating it. In this work, we propose Trigger-Invariant Contrastive Unlearning (TICU), a framework for mitigating textual backdoor behavior by enforcing prediction and representation invariance to trigger insertion. TICU constructs clean and trigger-inserted counterfactual pairs, then fine-tunes the model so that both inputs produce consistent output distributions and aligned hidden representations. To preserve clean-task performance, TICU also retains the supervised classification loss on clean data and constrains parameter drift from the original model. Extensive experiments across multiple datasets, model architectures, and attack settings show that TICU improves triggered accuracy and reduces trigger-induced prediction shifts compared with existing baselines, while maintaining competitive label-flipping performance and limiting clean-task degradation.
