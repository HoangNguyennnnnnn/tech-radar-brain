---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02741
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# CogArch: An Empirical Study of Human-Inspired Components in a Self-Improving Language Model Team

> Nguồn: https://arxiv.org/abs/2612.02741 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02741v1 Announce Type: new 
Abstract: Language models, when repeatedly fine-tuned on their correct answers, can become more accurate on some problems while losing the ability to solve others. We build CogArch (Cognitive Architecture), a team made up of one small language model whose design draws on how people solve problems. People often look at a problem in several ways (logically, creatively, or emotionally) and draw on memories of similar problems. CogArch therefore runs one model (Qwen2.5-1.5B-Instruct) as four persona-prompted specialists and a coordinator that learns which of their answers to submit, with an episodic memory of past problems. The team is retrained on whether its answers were correct after every 100 practice problems. In 21 preregistered runs, we remove one component at a time and compare the team on eight benchmarks with majority voting, multi-agent debate, and mixture-of-agents. We find that the specialists together often hold a correct answer that a single specialist misses, and the coordinator learns to select it more often than majority voting. Without memory, the range of problems that at least one specialist solves does not narrow during training, and the trained team improves over its untrained version on all eight benchmarks. It also has a higher average than the multi-call baselines, a lead that comes from code. Personas add little to the range of answers and lower the accuracy of most specialists. Contrary to our expectation, episodic memory lowers accuracy on questions where a similar past problem is recalled, while other questions are unaffected. Overall, our findings suggest that learning to select among several answers helps a language model improve from its own outcomes, while recalling raw past problems can lower its accuracy.
