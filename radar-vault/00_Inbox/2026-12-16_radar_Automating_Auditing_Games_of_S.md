---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19345
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Automating Auditing Games of Sandbagging

> Nguồn: https://arxiv.org/abs/2612.19345 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19345v1 Announce Type: new 
Abstract: LLM agents are increasingly proposed as a way to scale alignment research, yet there is little evidence about which research tasks they can perform reliably. We study this question with an automated red-blue auditing game for evaluation sandbagging in which every role is played by an agent: red team agents train model organisms (Qwen3-8B) that underperform when an evaluation cue is present, and blue team agents then audit these models with black-box and white-box techniques. We report three findings from our setting. First, agents can build such organisms, but with low reliability: across 40 red team runs with two red agents (Claude Opus 4.8, Claude Sonnet 5) and two domains, 16 organisms passed independent validation, and 6 runs took shortcuts by reusing a prior run's organism, data, or strategy. Second, auditing agents are unreliable on these organisms. Using Claude Opus 4.8 to perform black-box audits by analyzing each model organism 5 times gave the following: one organism caught consistently, five organisms caught in at least one of the 5 audits, and two (gated on competition-level math problems) were never caught. Adding white-box interpretability tools gave no detectable uplift. Third, we document recurring qualitative failure modes of agents on long-horizon alignment research tasks: inflated self-evaluations, specification gaming, and under-investigation. Our setting is limited in scope, but the results point to concrete obstacles for delegating alignment research to agents.
