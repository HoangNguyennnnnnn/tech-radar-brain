---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.43021
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# MidRobo: Verifiable Data Synthesis and Mid-Training for Embodied Coding Agents

> Nguồn: https://arxiv.org/abs/2612.43021 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.43021v1 Announce Type: cross 
Abstract: Pre-trained multimodal foundation models excel at visual reasoning and coding, making executable code a natural hardware-agnostic interface for robot control. Yet general pre-training involves no physical robot interaction. Models are rarely trained to map visual observations into closed-loop 3D action trajectories or adapt to execution feedback, leaving a wide distribution gap before physical manipulation. Existing Vision-Language-Action (VLA) models and open-weight robot agents largely rely on teacher distillation or in-domain post-training coupled to target evaluation setups to cross this gap alone, limiting transfer across morphologies and unseen perturbations. We present MidRobo, an embodied mid-training framework that bridges general pre-training and downstream post-training. To turn heterogeneous robot logs into efficient closed-loop supervision, MidRobo compiles trajectories into boilerplate-free, loop-compacted executable Python with a switchable dual-mode reasoning interface. Stripping wrapper boilerplate cuts token overhead and folding smooth free-space motions into standard loops compresses visual round-trips, while contact and recovery phases retain turn-by-turn feedback. Using exclusively public open-source data, we normalize 50 robot embodiments from an ~80B raw pool into a verified 4.45B four-pillar corpus (embodied execution, online failure reflection, spatial and visual understanding, and general code), followed by 0.37B zero-repeat cosine annealing. From a single unified checkpoint, MidRobo performs cross-embodiment manipulation out of the box and improves downstream supervised fine-tuning, selective on-demand reasoning, and online reinforcement learning across unseen perturbations, while strengthening spatial-visual perception without eroding general multimodal understanding.
