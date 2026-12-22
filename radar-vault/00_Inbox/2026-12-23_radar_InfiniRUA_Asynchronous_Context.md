---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32891
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# InfiniRUA: Asynchronous Context Compaction for Continuous Robot Use

> Nguồn: https://arxiv.org/abs/2612.32891 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32891v1 Announce Type: new 
Abstract: As a robot-use agent (RUA) moves between tasks, new observations and earlier instructions compete for space in its context window. Waiting for a summary can delay the next action. We present InfiniRUA, a runtime that separates active working memory from completed-task history. It summarizes older records in the background as the agent works on the next task. A joint local-global controller forecasts token growth in the history and full prompt to schedule compaction and bound summary length. Each of four layout and scheduling configurations ran one ten-hour LIBERO session with auxiliary recall prompts and limits of 32,768 input tokens and 16 images per request. Both hierarchical configurations solved 56 of the first 80 matched instances, compared with 49 for both flat configurations. On these instances, elapsed time under adaptive scheduling was 6.2% shorter with hierarchical history and 24.8% longer with flat history than under fixed scheduling. Across full sessions, InfiniRUA used 13.4% fewer logical tokens per success than Flat APEC but completed fewer tasks per hour (7.40 vs. 8.30). In a four-block test with explicit instruction retention, InfiniRUA placed a bowl correctly but cited an outdated instruction.
