---
type: rss-capture
created: 2027-01-02
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.49973
published: "2027-01-01T00:00:00.000Z"
signal: hf 17
---

# ABForge: Advancing Experimental Reasoning in LLMs from Verification Targets to Controlled Ablation Design

> Nguồn: https://arxiv.org/abs/2612.49973 · 📅 2027-01-01T00:00:00.000Z

👍 17 (Hugging Face Daily Papers) · code: https://github.com/SlowGuess/Abforge — Ablation studies test which components of a method are responsible for its results. Designing one requires two decisions: what to test, and how to test it with a controlled comparison that changes only the target factor. We formulate these decisions as two tasks, Ablation Objective Identification and Ablation Experiment Synthesis, and present ABForge, a post-training framework for both. ABForge reconstructs complete ablation specifications from papers, recovering the baselines and protocols that ablation sections leave out, and synthesizes reasoning traces with an audit loop: a generator that sees only the task input drafts an answer, and an auditor that sees the full paper critiques it. We train Qwen-3-8B on these traces with SFT and then GRPO with task-specific rewards, yielding ABForge-8B. To evaluate both tasks, we introduce Ablation-Eval, a benchmark of 1,000 expert-annotated instances with target-specific rubrics. On a 200-instance evaluation subset, ABForge-8B improves objective identification from 45.8 to 59.2 and experiment synthesis from 51.8 to 67.8, outperforming all evaluated open-source models released before it, including much larger ones. It also improves over the base model on the external AbGen and AblationBench benchmarks. Removing the audit loop lowers experiment synthesis by 10.3 points. These results point to paper-grounded post-training as a path toward LLMs that design reliable experiments.
