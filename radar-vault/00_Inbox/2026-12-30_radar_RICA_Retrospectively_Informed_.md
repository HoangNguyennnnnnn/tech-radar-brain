---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.42666
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# RICA: Retrospectively Informed Credit Attribution for Agentic Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.42666 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.42666v1 Announce Type: new 
Abstract: Agentic reinforcement learning (RL) trains language models through multi-turn interactions, yet sparse trajectory-level rewards offer little guidance on which decisions contributed to the outcome. On-policy self-distillation (OPSD) provides denser feedback by rescoring student actions under privileged context such as task skills. However, teacher preference alone does not establish whether an action advanced the task. We propose Retrospectively Informed Credit Attribution (RICA), which learns from past outcomes when to trust local teacher-student signals and uses them to assign credit across turns and tokens. RetroBank fits a compact sequence model to recent successful and failed trajectories. Given a completed trajectory and its outcome, forward-backward smoothing estimates turn-level credit. CreditLens then measures each decision token's influence on that same credit estimate through exact local posterior reweighting. The resulting weights scale policy advantages while preserving their sign, requiring no intermediate labels or extra rollouts. Evaluated on ALFWorld, WebShop, and SearchQA across Qwen3-4B and Qwen3-8B, RICA improves over GRPO and strong self-distillation baselines, reaching 79.7% ALFWorld success (+11.5 points over GRPO) and 88.2 WebShop Score at 8B, with 4B ablations showing gains from outcome calibration, terminal conditioning, and token weighting. Code is available at https://github.com/fantasyjjay/RICA-OPSD
