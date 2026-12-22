---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32032
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# WitnessPlay: Autonomous Counterfactual Discovery Outperforms Frontier Judges in Reasoning RLVR

> Nguồn: https://arxiv.org/abs/2612.32032 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32032v1 Announce Type: new 
Abstract: Post-training open-weight large language models (LLMs) with Reinforcement Learning with Verifiable Rewards (RLVR) is bottlenecked by static, human-curated training sets that quickly become too easy, waste training rollouts on uninformative prompts, and miss a model's remaining reasoning blind spots. Self-play offers a scalable alternative by generating new verifiable tasks automatically, yet existing diagnosis-guided curricula rely on natural-language LLM judges to explain model mistakes. Across eight benchmark settings, we find that verbal error attribution degrades sharply as rule complexity grows: frontier judges (GPT-5.1 and Claude Sonnet 4.6) reach 93%-94% agreement on simple synthetic schemas yet fall to 16%-57% on complex real-world rules, even when shown full chain-of-thought reasoning traces. We introduce Autonomous WitnessPlay, an optimizer-agnostic self-play framework that replaces prose judges and hand-written bug catalogs with counterfactual program mutation of an executable verifier. Starting from an empty fault library, WitnessPlay toggles semantic switches inside the verifier to identify which rule perturbations reproduce a model's wrong answers, estimates predictive fault probabilities with a slip-inclusive mixture model, and synthesizes label-balanced tasks on unseen specifications without live screening. Across 185 trained open-weight policies spanning five rule-reasoning domains, two model families (Qwen3 and DeepSeek-R1-Llama), and both direct and chain-of-thought reasoning modes, WitnessPlay raises six-setting real-world accuracy from 69.2% to 81.5% (and up to 93.3% with extended reasoning), beats frontier-judge curricula, cuts rollout waste in every setting, and induces verifiable mid-trace self-correction.
