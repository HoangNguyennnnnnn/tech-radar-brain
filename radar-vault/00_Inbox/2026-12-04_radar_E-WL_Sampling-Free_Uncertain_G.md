---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03503
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# E-WL: Sampling-Free Uncertain Graph Embeddings

> Nguồn: https://arxiv.org/abs/2612.03503 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03503v1 Announce Type: new 
Abstract: Edges in many real-world graphs carry existence probabilities, and evaluating structural queries over such uncertain graphs is #P-hard under Possible World Semantics (PWS). We ask whether a single fixed-length vector can serve as a whole-graph surrogate for learning over uncertain graph collections, and present Sketch-EWL, a closed-form, training-free, and inductive embedding that requires no possible-world enumeration. Its core, Expected-WL (E-WL), augments the Weisfeiler--Lehman test with the closed-form mean and variance of neighborhood label counts in linear time. We prove these are the exact first two PWS moments of the label counts with node labels fixed across possible worlds, that the variance channel strictly refines the mean-only scheme, and that topology-only embeddings are provably blind to uncertainty. A deterministic count-sketch then compresses the E-WL tokens into a fixed-length, training-free vector, whose guarantees carry end-to-end. Empirically, Sketch-EWL attains ARI 0.97-1.00 on uncertainty-driven clustering where Graph2Vec is at chance, runs three orders of magnitude faster than sampling 100 possible worlds while achieving nearly double the ARI, attains the highest mean accuracy on all four real-world brain-connectivity datasets (up to 84.8% accuracy and 0.941 AUC) and, across 137 real graphs as large as 106M edges or 59M nodes, runs at a 1.72x median slowdown over standard WL. The same E-WL features can further augment message-passing GNNs, yielding accuracy gains in some settings.
