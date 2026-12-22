---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32115
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ChipSeer: Bringing Visual Intelligence to Chip Physical Design

> Nguồn: https://arxiv.org/abs/2612.32115 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32115v1 Announce Type: new 
Abstract: Engineers inspect chip layouts alongside electronic design automation (EDA) reports to assess placement, routing and timing. Can a vision-language model (VLM) learn to answer questions about a layout from its image? We present ChipSeer, a framework that pairs images of OpenROAD checkpoints with answers derived from the layout database and static timing analysis. The same checkpoint can be rendered in multiple styles without recomputing labels, and the tool outputs provide a common reference for training and evaluation. We evaluate six question families on 626 questions covering 13 held-out design-technology combinations. On the 358 questions from seven previously unused combinations, fine-tuning Qwen3-VL-4B on 149 layouts raises the mean score from 0.293 to 0.408. Across all 626 questions, the corresponding means are 0.275 and 0.394. Training on 806 layouts with more optimization steps yields 0.437 overall, compared with 0.453 for the highest-scoring hosted model tested. The largest gains come from locating dense or heavily wired regions and comparing wirelengths. Timing results vary by task, and adding layout images to placement reports changes final-slack comparison accuracy from 71% to 72%, with an interval for the difference that includes zero.
