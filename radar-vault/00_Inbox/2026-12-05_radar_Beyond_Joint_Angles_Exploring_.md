---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05802
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Beyond Joint Angles: Exploring Structured Kinematic Representations for LLM-Based Motion Understanding

> Nguồn: https://arxiv.org/abs/2612.05802 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05802v1 Announce Type: new 
Abstract: Effective human motion understanding with large language models (LLMs) requires representations that capture meaningful kinematic information in textual form. Existing Structured Motion Descriptions (SMD) primarily describe individual joint-angle changes and global movement, leaving open how multi-joint relationships and temporal organization contribute to motion understanding. Inspired by biomechanics, we investigate three complementary kinematic representations: inter-joint coordination, shared motion phases with regional activity, and proximal-distal chain relations. Under a common LoRA adaptation protocol using Qwen2.5-7B-Instruct, we evaluate eight representation configurations that vary information content, token budget, and record organization across 926 test questions covering 321 motions from BABEL-QA and HuMMan-QA.
 In an exploratory analysis of 230 body-part questions, all seven variants outperform the Compact SMD baseline. Joint Phases achieves the largest improvement, increasing accuracy from 66.09% to 75.22% (unadjusted 95% motion-cluster bootstrap CI for the difference: 4.37-14.09 percentage points), with gains on both datasets. Notably, 16 of the 21 net additional correct answers concern body-part involvement before or after a reference event. Action and direction accuracy show no consistent improvement across representations. These findings highlight the importance of aligning kinematic representation design with the semantic and temporal information requirements of motion understanding tasks.
