---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.10865
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Structure-from-Motion by Looping a Feedforward Transformer

> Nguồn: https://arxiv.org/abs/2612.10865 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.10865v2 Announce Type: replace 
Abstract: Feedforward 3D reconstruction models predict cameras and geometry in a single pass: unlike classical Structure-from-Motion, they cannot refine their estimates, and their accuracy drops on more difficult problems. We trace this degradation to their fixed depth: in a controlled study, trained transformers propagate pose information only locally through the graph of overlapping views, and the depth they need grows linearly with the view-graph radius. We propose a simple, architecture-agnostic recipe that loops a pretrained feedforward model, adding depth at test time by reusing its weights and letting the model correct its own estimate, with the image encodings re-injected at every iteration as an anchor. Trained at random depths with the memory of a single pass, it stays stable far beyond its training horizon and adapts its iterations to each input. Applied to VGGT-$\Omega$, the recipe yields LoopMap, which outperforms all feedforward and optimization-based baselines in camera and geometry accuracy across 23 datasets on average, with margins that grow on hard view graphs and long sequences. Iterating improves accuracy even on the easiest view graphs, and the same model also reconstructs scenes incrementally, hierarchically, or across sessions without being trained for it. We release model weights and code.
