---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02997
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning

> Nguồn: https://arxiv.org/abs/2612.02997 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02997v1 Announce Type: new 
Abstract: In multistep mathematical reasoning, each step builds on earlier ones. An early error can carry over to later steps and compound until the reasoning fails. An important question for reliable reasoning is how to use past corrections to recognize steps that are prone to error and decide when to prompt a model to check its work before it proceeds. We introduce E2SG (Experience to Streaming Guidance), a streaming guidance framework that draws on past solutions and corrections to identify common sources of error and ways to check and revise the reasoning. When the solver agent reaches a step that has caused problems in the past, the guidance agent can use the reasoning so far to prompt the solver to check that step before continuing. Once the answer is complete, the system verifies it, corrects it if needed, and uses the full record to update its experience library. The process requires no updates to model parameters. We evaluate four large language models on five mathematical problem sets, using each set both to accumulate experience and to evaluate performance. Average accuracy rises from 42.2% when the models solve the problems independently to 59.3% with the full E2SG framework. These results support the value of E2SG for mathematical problem solving and illustrate how models revise individual reasoning steps in response to guidance.
