---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05155
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Garbage In, Verified Out When the Verifier Is Wrong

> Nguồn: https://arxiv.org/abs/2612.05155 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05155v1 Announce Type: new 
Abstract: A growing family of AI systems lets a large language model propose an answer and accepts it only after an external checker, called a verifier, approves it. The design assumes that the verifier is right. This retrospective case study examines a pipeline for repairing household travel-survey records in which the verifier was wrong, because a data-loading defect made it compute travel speeds from a column that did not hold trip distance. Its speed alerts therefore asserted violations that the data could not support, which we call phantom constraints, and six language models, from GPT-4o to a local 7B model, completed 10,090 person-level repairs against them without a single refusal. The prompt required the models to resolve every alert, so compliance was expected, and nothing in the loop checked the verifier. Model output that questioned the faulty distance value appeared in at least 0.38% of repairs (95% CI [0.26, 0.51]), a floor under our coding rubric because responses that the keyword search did not flag were not sampled. In the pipeline as run, walking among affected travelers fell from roughly seven in ten trips to under one in ten for five of the six models. We argue that such repair loops need explicit checks on where the verifier's inputs come from.
