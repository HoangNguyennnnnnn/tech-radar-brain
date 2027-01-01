---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.24651
published: "Fri, 01 Jan 2027 00:00:00 -0500"
---

# Piccolo-1.5: Multimodal Decision Models through Data-Driven Recursive Self-Improvement

> Nguồn: https://arxiv.org/abs/2611.24651 · 📅 Fri, 01 Jan 2027 00:00:00 -0500

arXiv:2611.24651v2 Announce Type: replace-cross 
Abstract: Building on Piccolo 1.0, we present Piccolo-1.5, a family of 4B, 9B, and 27B multimodal decision models. Across 79 benchmarks spanning text, multimodal, and cybersecurity decisions, each model leads its comparison group by both mean score and average capability rank. Piccolo-1.5 outscores Piccolo 1.0 in 204 of 237 benchmark comparisons (86.1%), including all 16 cybersecurity benchmarks at 27B. We use data-driven recursive self-improvement (RSI) to co-evolve models and training data. We extend the decision interface with three primitives. BBox enables spatial grounding for computer use, Multi-Choice answers several questions about one observation in a single forward pass, and Rationale explains a selected action on demand. Research agents synthesize data and train specialists to address shared errors, then use capability profiles to select checkpoints for layer-wise merging. Three findings emerge from our RSI experiments. Higher overall scores can mask persistent regressions in individual capabilities. Under the same training recipe, three 27B backbones each led on a different benchmark. At fixed weights, reusing layers at inference raised the mean score across three public benchmarks at every size. We release Piccolo-1.5 to advance research on general-purpose decision models through data-driven RSI.
