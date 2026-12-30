---
type: rss-capture
created: 2026-12-31
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.46251
published: "Wed, 30 Dec 2026 00:00:00 -0500"
---

# Code-Guided Policy Learning

> Nguồn: https://arxiv.org/abs/2612.46251 · 📅 Wed, 30 Dec 2026 00:00:00 -0500

arXiv:2612.46251v1 Announce Type: new 
Abstract: Recent advances in coding agents have demonstrated remarkable capabilities in solving complex robotic manipulation tasks by generating and iteratively refining executable programs. However, current methods either rely on agents for direct robot control, incurring high latency and inference costs, or deploy executable programs, whose development requires considerable effort to ensure robustness in real-world environments. A promising solution is to distill the task-solving capabilities of coding agents into neural policies, but existing approaches primarily rely on offline demonstration generation, limiting the effectiveness of the capability transfer. In this work, we introduce Code-Guided Policy Learning (CGPL), a general agent-to-policy learning paradigm that leverages executable programs to guide neural policy learning. We instantiate CGPL by enabling coding agents to construct closed-loop programmatic teachers using privileged simulator states, which provide action supervision for RGB-based policies through on-policy distillation. Beyond initial teacher construction, we introduce Student-Aware Teacher Refinement, allowing coding agents to diagnose student failures and iteratively revise teacher programs to improve student learnability. CGPL achieves average success rates of 98.4% on DexJoCo and 94.4% on EmbodiedSWE with simple CNN--MLP policies of only 3.1--4.5M parameters, outperforming the strongest learning-based baselines by 23.2 and 28.1 percentage points. We further demonstrate zero-shot sim-to-real transfer across three real-world manipulation tasks, where the learned policies exhibit generalization to object placements, failure recovery, and robustness to external perturbations. Project page: https://yutong021.github.io/CGPL
