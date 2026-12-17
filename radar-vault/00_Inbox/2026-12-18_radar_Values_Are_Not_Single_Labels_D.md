---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26341
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Values Are Not Single Labels: Distributional Value Profiling Across Groups and Contexts

> Nguồn: https://arxiv.org/abs/2612.26341 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26341v1 Announce Type: new 
Abstract: Human values are not single labels, but distributions: they vary across individuals, contexts, and their relationships with other values. Yet most alignment approaches still compress group-level values into scalar scores or single representative targets, obscuring within-group variation and context-dependent expression. We introduce Distributional Value Profiling, a framework for representing group-level value expression as distributions over expression modes, intensity, and inter-value relationships. Using large scale text corpora associated with cultural, political, and religious groups, we construct profiles that capture how values are expressed, how strongly they are emphasized, and how they relate to one another. We then model context-dependent shifts in these profiles using optimal transport, revealing structured redistributions of value expression across situations. To investigate how these profiles can support alignment, we use them as targets for prediction and activation-based steering. A lightweight profiling model predicts held-out expression distributions, intensity summaries, and contextual shift magnitudes within the constructed value and context space, while profile-derived steering improves average agreement with survey-response distributions at inference time across the evaluated benchmarks. Together, these results establish distributional value profiling as a concrete step toward pluralistic alignment, treating within-group diversity not as noise to be averaged away, but as structure to be measured, predicted, and used to guide model responses.
