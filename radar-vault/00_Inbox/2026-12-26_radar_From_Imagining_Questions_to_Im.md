---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.35255
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# From Imagining Questions to Imagining Tools: Building Executable World Models for Simulation Question Answering

> Nguồn: https://arxiv.org/abs/2612.35255 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.35255v2 Announce Type: replace-cross 
Abstract: In simulation question answering, an agent can often infer which dynamics to compute from the question itself. We ask how an agent should prepare an executable world model when it must choose its tools before the question arrives. We study two uses of imagination. An agent imagines questions about an observed scenario to select existing tools, then uses those questions to specify and implement computations it believes are missing. We compare four acquisition policies on 990 questions across four simulated environments. With fallback prediction available, selecting tools by development frequency yields the highest accuracy in all twelve model--environment comparisons. Of 3,158 proposed tools, 30 pass validation. Among the 3,128 rejections, 1,730 final programs run without reported errors but answer no validation questions. None of the 1,166 proposals initially rejected for insufficient coverage passes after revision. Generated tools directly supply four correct answers to two distinct questions. The policy that only imagines questions answers all four correctly with fallback prediction and abstains on all four without it. Thus, when fallback prediction is available, every measured gain in accuracy from offering construction comes from other cases. Assessing what imagination adds to a world model requires tracking both where a program can make a prediction and whether the agent already has a way to answer.
