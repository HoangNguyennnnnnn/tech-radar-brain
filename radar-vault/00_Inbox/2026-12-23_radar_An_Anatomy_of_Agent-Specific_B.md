---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32710
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# An Anatomy of Agent-Specific Bugs in LLM-Based Multi-Agent Systems

> Nguồn: https://arxiv.org/abs/2612.32710 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32710v1 Announce Type: new 
Abstract: Multi-agent systems (MAS) built on large language models (LLMs) are increasingly implemented with agentic frameworks. Their failures are hard to localize, and many raise no error at all. Prior studies classify agent framework bugs by root cause and symptom, but none uses the fix to locate where a bug originates in the agent's execution or tests how that origin relates to how the bug manifests. We study 303 fixed agent-specific bugs from six widely used agentic frameworks, each paired with its merged repair, and label each bug along three dimensions: root cause, lifecycle origin, and manifestation. Control- and data-logic faults in the orchestration code form the largest group of root causes. A second class is specific to multi-agent coordination: faulty handoffs and lost shared context. Most defects arise as the agent turns its plan into tool calls and executes the workflow. Where a defect originates is associated with how it manifests: defects at the model-tool boundary raise explicit errors, whereas defects in the agent's output pipeline fail silently. Silent failure is the most common manifestation, which makes detection a key reliability challenge. We release the labeled dataset.
