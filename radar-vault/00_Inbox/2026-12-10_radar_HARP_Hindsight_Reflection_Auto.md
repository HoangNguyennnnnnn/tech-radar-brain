---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13865
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# HARP: Hindsight Reflection Autonomously Improves Robot Policies

> Nguồn: https://arxiv.org/abs/2612.13865 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13865v1 Announce Type: new 
Abstract: Real-world robot policies must operate in unseen settings and perform tasks beyond the support of their training data. While scaling up pretraining has enabled broadly capable robot policies, learning autonomously from experience allows policies to continually improve as they encounter new scenarios. A central challenge to achieving this is incorporating prior knowledge into the learning process, allowing robots to interpret their mistakes and determine how to improve their behavior with the benefit of hindsight. To address this, we introduce HARP, a general framework for autonomous improvement of language-conditioned robot policies through hindsight reflection. HARP uses the prior knowledge and semantic reasoning capabilities of a vision-language model to reflect on robot experience, determining which decisions led to successful outcomes, caused failures, or introduced risks even when no failure occurred. This feedback is converted into subtask-level corrections, aligned with an overall task strategy. These corrections supervise ongoing updates to a high-level policy, improving its ability to guide the language-conditioned low-level policy through subsequent interactions. To incorporate prior-knowledge guidance at inference time, we apply best-of-N using a VLM-based foresight critic, which we term FLUTE, that judges the policy's outputs and selects the most promising candidate. We instantiate HARP and FLUTE for autonomous driving. Combined, they yield an 8.5% improvement over the base policy in driving performance on a challenging subset of the Bench2Drive benchmark and a 17.5% improvement on a subset of the Fail2Drive benchmark. For code, checkpoints, and more examples, please visit our website: harp-flute.github.io
