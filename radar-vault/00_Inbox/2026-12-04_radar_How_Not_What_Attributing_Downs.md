---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03331
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# How, Not What: Attributing Downstream Predictions to Named Concepts in Geospatial Foundation Model Embeddings

> Nguồn: https://arxiv.org/abs/2612.03331 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03331v1 Announce Type: new 
Abstract: Geospatial foundation models (GFMs) are increasingly used as frozen representations for downstream prediction, but their embedding dimensions lack direct physical meaning, making standard feature attribution difficult to interpret. We introduce Geospatial Concept Attribution (GCA), a method for explaining not what GFM embeddings encode, but how trained models use them to make predictions. GCA re-expresses expected gradients along Geospatial Concept Vectors (GCVs), directions fitted from labeled geospatial covariates. To obtain compact, additive explanations, we greedily select a subset of concepts and orthonormalize their directions using symmetric L\"owdin orthonormalization. This yields concept-level contributions that sum to the model attribution within the selected span, while explicitly accounting for the unexplained residual. GCA provides local explanations at individual locations, global explanation across the trained region, and attribution regimes, groups of locations that share similar attribution patterns. Across five GFMs and two geographic regions, a median of four to nine concepts captures 78-95% of attribution variance for 17 regression targets and 71-88% for 19 classification targets. By shifting the focus from what GFMs encode to how downstream models use their representations, GCA makes geospatial predictions interpretable in terms of named properties of the Earth's surface.
