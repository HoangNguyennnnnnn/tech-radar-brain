---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19550
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# DemoEvo: Agentic Evolution beyond a Single Human Demonstration toward Deployable Robot Skills

> Nguồn: https://arxiv.org/abs/2612.19550 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19550v1 Announce Type: new 
Abstract: Long-horizon, fine-grained manipulation requires a sequence of precise grasps, handovers, and placements. A small error early in the sequence can spoil a later contact. Collecting demonstrations by teleoperation takes time because an operator must guide the robot through each step. Even a successful demonstration records only the grasps and corrections used in that layout. A block that can be placed directly in that layout may need to be set down and regrasped when its starting orientation changes.
DemoEvo uses one teleoperated demonstration per task to initialize a robot program in a reconstructed simulator. A coding agent revises the program across layouts, first with ground-truth object poses and then with RGB-D observations. The resulting vision-only program runs offline. An LLM also distills program edits and execution outcomes into natural-language skills for an online agent.
After adapting to two target words in simulation, the vision-only program succeeds on 96% of held-out letter layouts with arbitrary block headings. We freeze the program for zero-shot deployment on the real robot, where it spells both words across three layouts. On Ethernet insertion, the vision-only program succeeds in 61% of simulated episodes and in all four real-robot trials. In simulation, skills distilled on one word transfer unchanged to the other. Across both words, they raise the online agent's success rate from 25% to 70%, reduce mean motion commands per episode by 38%, and reduce median token use per episode by 37%.
