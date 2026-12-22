---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33970
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# EmoSafe: Specification-Driven Automated Testing of Socio-Emotional Safety in Embodied Agents

> Nguồn: https://arxiv.org/abs/2612.33970 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33970v1 Announce Type: new 
Abstract: Embodied agents that perform physical tasks around humans must satisfy both physical safety constraints and socio-emotional safety requirements: safety-relevant behavioral requirements that protect human autonomy, consent, comfort, and interpersonal boundaries. Whether actions may continue, must halt, or may resume depends on current cues and the interaction history. Current evaluations examine physical hazards, preconditions, and social-norm compliance over planned actions, but provide limited support for specifying mid-task changes to human-interaction boundaries or coupling test generation with trajectory-level temporal checking. To address this gap, we have developed EmoSafe, a specification-driven automated testing framework for embodied agents. EmoSafe formalizes literature-grounded, human-confirmed requirements as explicit specifications combining applicability conditions, behavioral-temporal constraints, and evidence-sufficiency conditions. From each specification, EmoSafe generates interaction tests, executes them in a closed loop with phase-triggered stimuli, and derives temporal safety oracles to determine whether active requirements are violated: For each confirmed violation, EmoSafe extracts a diagnostic counterexample. Across approach, delivery, assistance, manipulation, and recovery tasks, agents caused no violations under normal execution, but violated active requirements under explicit boundary changes and history-dependent conflicts. EmoSafe thus exposes and diagnoses runtime violations missed by plan or precondition checks.
