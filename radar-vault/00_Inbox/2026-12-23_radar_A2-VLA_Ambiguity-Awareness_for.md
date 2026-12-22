---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32655
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# A2-VLA: Ambiguity-Awareness for Vision-Language-Action Policies

> Nguồn: https://arxiv.org/abs/2612.32655 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32655v1 Announce Type: new 
Abstract: Vision-Language-Action (VLA) policies allow for robot manipulation using natural-language instructions and visual observations. However, ambiguous instructions may not provide the needed task information, making multiple objects plausible as manipulation targets. In this paper, we introduce Ambiguity-Aware Vision-Language-Action (A2-VLA), a zero-shot architecture for ambiguity-aware robot manipulation using frozen VLA policies. A2-VLA is the first architecture to jointly address ambiguity in both the natural-language instruction and visual observation. The intended manipulation task and corresponding target object are first inferred and verified using Vision-Language-Model (VLM) scene understanding and open-vocabulary object detection. Visually competing object regions are then inpainted with local background estimates to provide a target-conditioned visual observation. For ambiguous multi-object instructions, sequential object-level subtasks are separated by detecting completion of the current subtask and re-evaluating the updated scene before selecting the next target object. Unlike most existing frameworks, A2-VLA does not require task-specific VLA fine-tuning or additional user clarifications. Experiments in simulated single-arm robot and real-world bimanual robot-manipulation environments validate the higher Success Rates and Normalized Task Scores of A2-VLA compared to state-of-the-art methods. An ablation study confirms the contributions of the main A2-VLA architecture components. Our project page can be found at https://a2vla.github.io/.
