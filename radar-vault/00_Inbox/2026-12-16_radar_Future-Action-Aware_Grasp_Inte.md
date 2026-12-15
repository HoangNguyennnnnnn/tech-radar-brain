---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19756
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Future-Action-Aware Grasp Intent Reasoning for Multi-Step Service Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.19756 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19756v1 Announce Type: new 
Abstract: Multi-step service robot manipulation requires a grasp to support not only initial pickup but also the interaction that immediately follows. A physically stable grasp can still fail downstream if it occupies a functional region needed next. We study the action immediately following a pickup in a planned sequence as a local temporal condition for grasp-intent reasoning. We propose FARGrasp, which maps a high-level instruction to an ordered action sequence, pairs each pickup with its immediate successor, and fuses this local action context with the RGB observation in a CLIP-based multimodal reasoner to predict a discrete grasp intent. Rather than acting as a direct grasp label, the successor supplies task-transition context that constrains how the object should be grasped. The predicted intent then conditions a fixed point-cloud-based 6-DoF Intent-Conditioned Pose Executor (ICPE) for downstream grasp pose synthesis. LoRA adaptation raises LLaMA3-8B task success rate on ALFRED from 12.77% to 35.26% and subgoal success rate on WAH-NL from 20.53% to 24.30%. On our InstructPart-derived 68-class grasp-intent dataset, conditioning on the matched successor achieves 98.7% accuracy, outperforming the current-action-only variant (91.8%), the shuffled-successor variant (76.4%), and a zero-shot CLIP baseline (60.2%). Simulator execution traces, 3DAP pose evaluations, and real-robot demonstrations further confirm that immediate-successor context provides an effective interface between action planning and task-compatible grasp selection.
