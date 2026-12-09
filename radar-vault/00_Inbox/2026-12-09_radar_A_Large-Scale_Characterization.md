---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.11778
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# A Large-Scale Characterization of Human-Driven Agentic Workloads

> Nguồn: https://arxiv.org/abs/2612.11778 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.11778v1 Announce Type: cross 
Abstract: Coding agents are becoming a rapidly growing source of LLM inference traffic, yet their workload characteristics remain poorly understood. Existing workload studies primarily focus on general LLM traffic, thus providing limited insight into the behavior of agentic workloads. In this work, we aim to bridge this gap by studying 3.7 months of production traffic from FreeInference, spanning 209B input tokens and 12K sessions across 13 agent harnesses, revealing workload properties hidden through traditional request-centric studies of LLM serving.
Our analysis shows that most agentic sessions are long-lived, consisting of bursts of LLM-tool loops separated by long user idle periods. Contexts grow substantially but are mostly cached, while outputs remain short, causing cache reads to dominate token volume and API cost. Active session latency is dominated by tool execution, yet tool parallelism remains uncommon. Prefix reuse is disrupted by long user idle periods and context mutations performed by the harnesses. We find that a 15-minute KV-cache retention time captures most practical reuse, while longer retention times provide diminishing returns at substantially higher storage cost. The trace and analysis pipeline used in this work are available at https://github.com/HarvardMadSys/freeinference_agentic_trace.
