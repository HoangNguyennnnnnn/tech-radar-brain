---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30380
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Executable but Not Composable: Diagnosing Compositional Generalization Failures in Vision-Language-Action Models

> Nguồn: https://arxiv.org/abs/2612.30380 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30380v1 Announce Type: new 
Abstract: Vision-language-action (VLA) models have shown strong performance across a wide range of robotic manipulation tasks. As they are extended to more complex tasks, a natural requirement is compositional generalization, the ability to execute novel combinations of learned skills. However, current VLAs often fail at such recombination, and the reasons for this failure remain poorly understood. In this work, we study compositional generalization in VLAs through four progressively stricter levels, from executing low-level skills (e.g., moving the end-effector or closing the gripper) to following unseen multi-step plans composed of learned skills. We find that fine-tuned VLAs often rely on visual shortcuts rather than follow instructions, even for a single low-level skill. Skills that succeed individually remain fragile when chained, and following multi-step plans requires training on them. Most notably, even with such training, policies almost completely fail to recombine learned skills into an unseen task, although every constituent skill remains executable in isolation. Our analysis traces these failures to three factors: late termination of completed skills, early activation of upcoming skills, and limited coverage of skill combinations in pretraining. Targeting these factors, we highlight the value of compositional coverage in pretraining and show that supervision at skill boundaries and hierarchical execution substantially alleviate such failures, pointing to concrete directions for building compositional VLAs.
