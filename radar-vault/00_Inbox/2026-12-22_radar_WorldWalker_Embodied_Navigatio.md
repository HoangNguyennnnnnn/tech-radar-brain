---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30215
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# WorldWalker: Embodied Navigation as a Subtask for General-Purpose Agents

> Nguồn: https://arxiv.org/abs/2612.30215 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30215v1 Announce Type: new 
Abstract: Recent advances in embodied AI demonstrate the navigation capabilities of vision-language models (VLMs). However, many specialized vision-and-language navigation (VLN) systems use fixed, task-specific interaction loops, limiting their ability to adapt to complex, long-horizon navigation and to general-purpose tasks beyond navigation. Even with a harness designed to help them complete navigation tasks, frontier VLMs still exhibit failures such as losing their bearings during extended exploration or stopping prematurely after mistaking a visually similar candidate for the intended target. We introduce WorldWalker, an approach for equipping general-purpose agents with embodied navigation capabilities. We build WorldWalker-Harness (WWH) by extending a general coding agent with navigation capabilities to support interaction with both the physical and digital worlds. We use supervised fine-tuning (SFT) on interleaved image-text navigation trajectories and general-purpose agent data, then apply large-scale closed-loop reinforcement learning (RL) in simulation. Across four navigation benchmarks, WorldWalker-122B achieves an average success rate (SR) of 83.4%, up from 42.7% for its Qwen3.5-122B-A10B base model and surpassing GPT-6 Astra (79.2%). The more efficient WorldWalker-35B achieves 81.7% mean SR after on-policy distillation (OPD) from WorldWalker-122B followed by closed-loop RL.
