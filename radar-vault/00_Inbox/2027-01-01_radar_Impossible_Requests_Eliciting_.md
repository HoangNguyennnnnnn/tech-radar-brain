---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47694
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# Impossible Requests: Eliciting Library Hallucinations in Python Code

> Nguồn: https://arxiv.org/abs/2612.47694 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.47694v1 Announce Type: new 
Abstract: Hallucinations remain an unsolved problem in code generation. Studying them is difficult because repeated runs of the same prompt do not produce hallucinations consistently. To address this, we explore methods for finding recurring real-world scenarios that lack real or practical solutions, making them impossible for an LLM to solve. We use three methods that vary the LLM's input and observe whether this increases the hallucination rate. In current code benchmarks, state-of-the-art models hallucinate 3.2\% of the time. Using our strategies, we can triple this rate, even in larger models. Analysis shows that while not all of our examples are truly impossible, enough are to frequently elicit hallucinations. Our methods and resources will enable new, systematic investigations of hallucinations related to library use in code, which could in turn lead to solving the problem. Our code and dataset are available: https://github.com/SAIPLL/Impossible-Requests.
