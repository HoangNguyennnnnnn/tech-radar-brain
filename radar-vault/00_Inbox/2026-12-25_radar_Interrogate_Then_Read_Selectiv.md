---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38798
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Interrogate, Then Read: Selective Observation Access for LLM Agents

> Nguồn: https://arxiv.org/abs/2612.38798 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.38798v1 Announce Type: new 
Abstract: LLM agents often read an entire tool output to make a single next- action decision, even when most of it is irrelevant. In Interrogate, Then Read (ITR), the agent first sees a handle for the observation and asks a small set of typed questions about it. An open-weight System 1 decision model reads the observation and returns answer probabilities. A lightweight controller uses these probabilities, ob- servation length and, in one variant, action uncertainty to estimate whether reading the full text is worth its cost. We train the con- troller on paired decisions made with and without full observations. On web shopping, clinical records and a science simulator, we com- pare task completion, input tokens, and end-to-end latency against full reading, fixed confidence thresholds, and short summaries. The study examines when typed interrogation saves context and when errors in the System 1 model make direct reading necessary. Code is available at: https://anonymous.4open.science/r/interrogate-then- read-9705/
