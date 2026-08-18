---
type: rss-capture
created: 2026-08-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.21339
published: "Mon, 17 Aug 2026 00:00:00 -0400"
---

# KBSpec: LLM-driven Formal Specification Generation with Evolving Domain Knowledge Base

> Nguồn: https://arxiv.org/abs/2606.21339 · 📅 Mon, 17 Aug 2026 00:00:00 -0400

arXiv:2606.21339v2 Announce Type: replace 
Abstract: Automated formal specification generation is a key step towards program understanding and formal verification. Recently, due to the success of large language models (LLMs) in code generation, researchers have made early attempts to adopt LLMs for generating formal specifications. However, the lack of formal specification language corpora in the wild often makes LLMs fail to generate syntactically correct and semantically verifiable specifications. To mitigate this gap, we propose KBSpec, which augments LLMs with dual-source knowledge of formal specification languages: external knowledge from official documentation, and internal knowledge distilled from verifier feedback on LLM-generated specifications. KBSpec maintains a self-evolving knowledge base that is continuously updated from successful generation and repair trajectories, without any LLM parameter tuning or labeled training data. We evaluate KBSpec on Java Modeling Language (JML) specification generation with three LLM backends, and the results show that KBSpec improves verification pass rates by 14-32% over state-of-the-art LLM-based approaches, while producing the largest number of high-completeness specifications.
