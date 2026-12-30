---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.45408
published: "2026-12-29T00:00:00.000Z"
signal: hf 159
---

# GWM-Elysium-v1: Towards Agent-Driven World Models for Real-Time Omni Streaming Interaction

> Nguồn: https://arxiv.org/abs/2612.45408 · 📅 2026-12-29T00:00:00.000Z

👍 159 (Hugging Face Daily Papers) · code: https://github.com/OpenGWM/GWM-Elysium — Real-time interactive world modeling requires reasoning about how the world evolves and rendering these changes with rich audiovisual detail while maintaining consistency across interactions. Bridging this gap between intelligent planning and continuous generation remains a central challenge, as conventional generative models are primarily designed for offline synthesis. To address this challenge, we present GWM-Elysium-v1, an Agent-Driven Real-Time Omni Streaming Interactive World Model that unifies agent-based planning with real-time audiovisual generation. At its core, we co-design the Omni Planner and Omni Streaming Renderer around a stateful multimodal reference sequence, a unified control protocol that connects high-level intentions with fine-grained generation while preserving persistent world state across interactions. To make this capability practical for real-time interaction, we transform a bidirectional base model into a few-step, controllable causal omni-streaming renderer shared across seven tasks. Furthermore, to ensure coherent and responsive interactions, we introduce segment-aligned scoring with pre-switch frame context, reducing the seam break rate from 17.5% to 0.6% across 238 multi-turn sessions, and integrate real-time serving and spatial rendering for geometrically consistent spatial streaming interactions. GWM-Elysium-v1 outperforms its bidirectional base model across all five benchmarks, surpasses specialist editors and renderers, and achieves the top ranking on RefVIE-Bench, WorldDraft, and the generalization split of SolarRenderer-Bench, ahead of leading commercial models. These results demonstrate the potential of agent-driven omni-streaming generation as a unified foundation for interactive world modeling, opening up new possibilities for live creation, conversational avatars, spatial exploration, embodied play, and immersive interactive experiences.
