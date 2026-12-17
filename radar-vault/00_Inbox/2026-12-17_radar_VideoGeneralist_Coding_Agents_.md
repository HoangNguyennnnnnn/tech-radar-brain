---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23244
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# VideoGeneralist: Coding Agents Are Strong Video Reasoners

> Nguồn: https://arxiv.org/abs/2612.23244 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23244v1 Announce Type: new 
Abstract: Answering questions about long recordings or multiple related videos requires finding and relating a small fraction of their visual content. Which moments matter can depend on earlier observations, making visual inspection an iterative part of reasoning. Agentic video methods support this process, but rely on specialized tools, memory structures, and search procedures designed for the settings they target. We demonstrate that coding agents, designed for open-ended, multi-step problem solving in a terminal, are strong video reasoners without specialized design. We present VideoGeneralist, which adapts a minimally configured coding agent to video understanding, allowing it to compose visual reasoning procedures through a vision--language model (VLM) query interface rather than a hand-designed visual toolset. For each query, the agent selects the videos, temporal windows, and frame rate, then uses the response to decide what to inspect next. Its initial instructions describe only this interface, without prescribing reasoning strategies. Across cross-video reasoning, long-video understanding, and temporal action localization, \method matches or exceeds hand-designed agentic frameworks that use the same backbones. VideoGeneralist can also improve from experience: a separate proposer agent refines reusable instructions, or skills, from execution traces and task feedback while all model parameters remain frozen. With learned skills, VideoGeneralist achieves 65.6% accuracy on CrossVid, surpassing the prior best method by 2.7 percentage points. We also demonstrate cross-dataset skill transfer, with skills evolved on one dataset improving performance on other benchmarks. Project page: https://joefioresi718.github.io/VideoGeneralist_webpage/
