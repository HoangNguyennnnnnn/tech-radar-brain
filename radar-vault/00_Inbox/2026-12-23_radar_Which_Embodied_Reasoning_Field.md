---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32213
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Which Embodied Reasoning Fields Matter? An Intervention-Guided Compact Textual Interface for VLAs

> Nguồn: https://arxiv.org/abs/2612.32213 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32213v1 Announce Type: new 
Abstract: Explicit reasoning in vision-language-action models lets us inspect and edit decisions before a robot acts. Which parts of an embodied chain of thought are worth retaining, and what does it cost to keep them editable? We intervene on seven reasoning fields in a 1B model. Near gripper state transitions, coordinate fields that are expensive to generate have little direct influence on gripper predictions. Perturbing the motion command and its rationale together reduces accuracy by more than twice the sum of the individual drops. We introduce SparseSpec, which retains the current subtask and an editable motion command while accelerating generation through parameter-free suffix-based speculative decoding. The model generates a short spatial premise when needed. It reuses phrases from earlier decisions and verifies their tokens in parallel against the current observation. SparseSpec achieves 91.0% success across 3,330 LIBERO-90 episodes. With inputs and speculative decoding matched, it runs 3.12x as fast as the full reasoning model. In closed-loop simulations with matched fine-tuning, SparseSpec responds more reliably than the full model to edits requesting motion reversal or grasp interruption.
