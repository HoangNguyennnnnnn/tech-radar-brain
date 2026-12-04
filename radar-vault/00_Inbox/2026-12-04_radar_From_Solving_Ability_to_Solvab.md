---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03981
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# From Solving Ability to Solvability: A Two-Stage Verifiable Reward-based Policy Optimization Framework for Math Word Problem Generation

> Nguồn: https://arxiv.org/abs/2612.03981 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03981v1 Announce Type: new 
Abstract: Automatically generating reliable math word problems (MWPs) is both important and challenging. Although recent approaches based on large language models (LLMs) have shown promising progress, they still struggle to guarantee the solvability of generated problems. In this paper, we investigate how the intrinsic problem-solving capabilities of LLMs affect solvability in MWP generation and propose a novel Two-stage Verifiable Reward-based Policy Optimization framework (TVRPO) for training a more reliable problem generation model. In Stage 1, we introduce Solver-Enhanced Policy Optimization (SEPO) to train a Problem Solver Model, termed ProSolver, with substantially enhanced problem-solving ability. In Stage 2, ProSolver is repurposed as a calibration reward model to guide the training of a Problem Generator Model, termed ProGenerator, through our proposed Generation-Calibrated Policy Optimization (GCPO) method. For both stages, we design new verifiable reward functions and use carefully curated small-scale datasets to guide the training process. Extensive experiments using various LLM backbones demonstrate that TVRPO consistently improves the generation of solvable MWPs compared with strong baselines. Our work highlights the promising potential of explicitly incorporating problem-solving ability into the generation of mathematically rigorous content.
