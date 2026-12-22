---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.34655
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Beyond Code Generation: Evaluating LLM Agents' Software Engineering Capabilities via Board Game Digitization

> Nguồn: https://arxiv.org/abs/2612.34655 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.34655v1 Announce Type: new 
Abstract: Evaluating whether LLM coding agents can build complete, stateful software systems from dense written specifications remains a critical challenge in software engineering. Existing coding benchmarks primarily focus on short-program synthesis or repository repair, leaving open how faithfully agents implement interdependent rules that only interact over long execution histories. Systematically testing such interactions is also difficult because untargeted execution rarely reaches deep, rule-specific states. To address these challenges, our key idea is to use board game digitization with a non-visual interface to isolate executable rule logic and verify implementations via deterministic differential replay over rule-targeted histories. To this end, we introduce BG-100, a benchmark requiring coding agents to turn the written rules of 100 board games into non-visual Python engines, alongside BG-DIVER, a rule-directed test generator that uses an LLM to guide gameplay toward specific rule preconditions and construct replayable test vectors. By replaying identical action sequences on submitted and verified reference engines, this framework enables reproducible, fine-grained verification of multi-turn rule interactions, quantified by Rule Fidelity, while reaching deep game states that untargeted exploration fails to cover. Across five random seeds, BG-DIVER covers 88.2% of rule requirements on average, compared to 49.6% for untargeted exploration. Evaluating five models on 9,624 hidden tests, GPT-6.1 Sol achieves the highest mean Rule Fidelity (31.45/100) and a 16.0% full-suite pass rate, with interface violations being the most common first failure for every model.
