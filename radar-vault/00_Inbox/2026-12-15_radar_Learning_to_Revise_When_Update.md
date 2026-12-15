---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17973
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Learning to Revise When Updates Arrive Mid-Reasoning

> Nguồn: https://arxiv.org/abs/2612.17973 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17973v1 Announce Type: new 
Abstract: Users often update the details of a request while a model is in the middle of producing a reasoning trace to solve it. An update can invalidate parts of the reasoning the model has already done, requiring it to reflect what has changed while preserving what remains correct. Recent work shows that such interruptions and request updates substantially degrade model performance, even though the model can solve the updated request if it is given upfront. We extend the prior work's evaluation with new protocols for in-depth analysis and present a method to improve this ability through training. Our training uses an automated pipeline to synthesize training data, where a model needs to revise the parts of its reasoning invalidated by information updates while preserving the useful content of the reasoning. We then design reinforcement learning rewards to separately credit such revision and preservation. Our training brings significant and generalizable improvement to the model's robustness to updates, with accuracy gains of 4.1-8.6 percentage points on new datasets outside of the training domain.
