---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12404
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Constraint Lifecycle Tracking for Multi-Turn Instruction Following in Large Language Models

> Nguồn: https://arxiv.org/abs/2612.12404 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12404v1 Announce Type: new 
Abstract: Multi-turn instruction following is essential for reliable LLM-based assistants. However, when user requirements persist, change, or cease to apply across dialogue turns and topics, an assistant must determine which historical constraints remain valid for the current response. Existing methods often rely on concatenated history, retrieved context, or turn-level relations, leaving the validity of historical requirements to implicit model inference. As a result, LLMs may overlook long-distance constraints, incorrectly follow obsolete instructions, or inherit constraints from unrelated topics. We therefore formulate multi-turn instruction following as a constraint lifecycle tracking problem and propose CLIF, a training-free framework that explicitly tracks each constraint's topic scope and lifecycle state, enabling response generation to be guided by the currently applicable constraints. CLIF consists of three key modules: (1) Turn-level Semantic Parsing, which extracts turn-level semantic signals and normalizes constraint mentions; (2) Topic-aware Constraint State Tracking, which maintains a constraint state graph and updates evolving constraints across topic branches; and (3) Contract-guided Response Refinement, which compiles the current constraint state into an Active Contract for response generation, verification, and targeted repair. Extensive experiments across multiple LLM backbones on the challenging EvolIF benchmark show that CLIF consistently improves instruction-following performance and outperforms existing methods, with notable gains in long-horizon stability and failure recovery.
