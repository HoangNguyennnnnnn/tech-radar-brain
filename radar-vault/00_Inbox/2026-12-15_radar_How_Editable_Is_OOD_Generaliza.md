---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18094
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# How Editable Is OOD Generalization? Exploring Beyond Trained Weights

> Nguồn: https://arxiv.org/abs/2612.18094 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18094v1 Announce Type: new 
Abstract: The generalization of a neural network is typically assessed using the weights obtained through training. Yet a single trained solution may reveal only part of the out-of-distribution (OOD) behavior accessible nearby in weight space. How much can OOD performance vary while the model's in-distribution (ID) outputs remain approximately unchanged? We investigate this question across visual classifiers and distribution shifts using target-label-guided searches that approximately match the original model's logits on a fixed ID probe set. Small relative weight displacements yield both higher and lower OOD accuracies, despite limited changes in the evaluated ID outputs. The searches exhibit repeatable displacement directions across steps and random seeds, and reversing a displacement can reverse its effect on target accuracy. Higher OOD accuracy persists under small random weight perturbations, extending favorable outcomes beyond a single selected configuration. Interpolating between lower- and higher-accuracy weights also produces a gradual change in OOD accuracy while ID outputs remain approximately unchanged. However, weight changes that improve accuracy on one distribution often provide little benefit on another. Together, these findings reveal that nearby weights with approximately matching ID outputs can exhibit different OOD behavior.
