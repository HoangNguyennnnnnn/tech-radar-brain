---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14176
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# NOVA: Neural Observation for Informative-Redundant View Auditing in Learning with Noisy Labels

> Nguồn: https://arxiv.org/abs/2612.14176 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14176v1 Announce Type: new 
Abstract: Learning with noisy labels (LNL) aims to recover clean-label patterns from corrupted supervision, and it largely relies on the early-learning effect, where deep networks tend to fit clean and simple patterns before gradually memorizing noise. However, existing methods mainly exploit the early-learning effect at the classifier output (e.g., loss/confidence) or the feature representation layer, while overlooking the rest of the network's ability to distinguish clean data from noisy data. Motivated by this limitation, we propose NOVA, a neuron-centric framework that audits the early-learning effect at the neuron/channel granularity. To efficiently extract early-learning information across the entire network, NOVA extends neuron-importance propagation to noisy supervision and derives a conditional upper bound on the approximation error induced by noisy-label importance estimation under fixed layer-wise neuron budgets. Moreover, we introduce a hierarchical monotone dynamic programming strategy to allocate layer-wise selection quotas, enabling robust sample discrimination from informative neurons and redundant neurons. Extensive experiments show that NOVA selects more clean samples and improves accuracy, demonstrating its ability to effectively mine implicit early-learning effects in deep networks.
