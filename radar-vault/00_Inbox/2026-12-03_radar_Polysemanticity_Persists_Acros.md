---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02560
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Polysemanticity Persists Across Layers: Multi-Concept Feature Descriptions for Vision Models

> Nguồn: https://arxiv.org/abs/2612.02560 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02560v1 Announce Type: new 
Abstract: Automated interpretability methods use natural-language descriptions to characterize the concepts encoded by neural network features. However, methods for vision models typically assign a single description to each neuron, without accounting for neuron polysemanticity, which refers to neurons encoding multiple, potentially unrelated concepts. Existing single-description approaches therefore can provide an incomplete account of polysemantic neurons. We introduce PRISM-V, an unsupervised, architecture- and layer-agnostic framework that describes each neuron of a vision model by several scored concepts. PRISM-V groups a neuron's most strongly activating images into concept clusters in the embedding space of a self-supervised encoder, describes each concept cluster with a vision-language model, and scores each description by how strongly images synthesized from it activate the neuron relative to natural images; the dissimilarity of a neuron's descriptions and the number of distinct concepts whose descriptions pass this score measure its polysemanticity. Across ResNet18, a Places365 ResNet50, and ViT-B/16, the best description per neuron outperforms five single-label methods on all evaluated layers. We further characterize how description quality and polysemanticity evolve with depth and find that polysemanticity persists across layers, with approximately four distinct concepts per neuron on average after filtering unsupported and near-duplicate descriptions. Beyond reliable single neuron descriptions, PRISM-V enables the analysis of neuron interactions across layers, revealing how upstream neurons can contribute to the organization and disentanglement of concepts within vision models.
