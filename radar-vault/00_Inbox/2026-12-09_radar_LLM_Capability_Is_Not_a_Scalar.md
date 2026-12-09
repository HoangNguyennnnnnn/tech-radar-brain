---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12138
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# LLM Capability Is Not a Scalar: Measuring the Shape of Reasoning-Model Behavior with Path Consistency and Sampling Fingerprints

> Nguồn: https://arxiv.org/abs/2612.12138 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12138v1 Announce Type: new 
Abstract: Reasoning models are compared almost entirely by a single accuracy number, typically Pass@1 on a benchmark. But this number is a lossy projection: it collapses how a model produces an answer down to whether its first attempt is correct, discarding information that bears directly on deployment. We show that this lost structure is real by holding accuracy fixed and asking what still varies: two models with nearly identical Pass@1 can differ sharply in how consistently they reason across repeated attempts, and in how their accuracy scales as attempts accumulate. We introduce two complementary instruments for measuring it. Reasoning Path Consistency (RPC) quantifies how similar a model's reasoning paths are across repeated attempts, along lexical, structural, and semantic axes, with preliminary human-alignment evidence for its semantic variant. Parametric Sampling Fingerprints (PSF) fit a three-parameter curve to a model's Pass@k trajectory, summarizing how its accuracy grows with additional samples. Across sixteen models and four reasoning benchmarks, models with matched Pass@1 diverge substantially under both instruments-semantic path consistency differs by up to 0.17, and Pass@4 by up to 10 percentage points capturing distinct dimensions of behavior. We release the code and a dataset of 14,536 reasoning attempts. Capability, we argue, is not a scalar: it has a shape, and measuring that shape reveals differences that accuracy alone conceals.
