---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38127
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# Propose, then Execute: A Fine-Tuned VLM Navigator with a Lattice Map Executor for Human-Aware VLN

> Nguồn: https://arxiv.org/abs/2612.38127 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38127v1 Announce Type: new 
Abstract: In human-aware vision-and-language navigation, an agent must follow route instructions while avoiding people in motion. We separate route interpretation from motion planning. A Qwen3-VL-4B navigator initialized from SimpleVLN proposes short moves. A map executor uses onboard RGB-D and the agent's pose to plan each move with lattice A*, accounting for nearby people and learned collision risk. We train the navigator with rejection-sampling fine-tuning (RFT) and group relative policy optimization (GRPO) with the executor in the loop. On the 300 val_unseen episodes used for model selection, adding only the map executor raised SimpleVLN's local score from 20.58 to 38.57. Our final system scored 45.05. Our team placed fifth in Track 2 on the official test set and passed the organizers' reproducibility check.
