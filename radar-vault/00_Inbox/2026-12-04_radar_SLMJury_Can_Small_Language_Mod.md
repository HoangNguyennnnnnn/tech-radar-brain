---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2606.07810
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# SLMJury: Can Small Language Models Judge as Well as Large Ones?

> Nguồn: https://arxiv.org/abs/2606.07810 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2606.07810v2 Announce Type: replace 
Abstract: Large language model judges are costly, slow, and opaque. We introduce SLMJury, a framework for evaluating small language models (SLMs) as budget-conditioned judges of closed-ended correctness and open-ended quality. We compare 16 SLM judges (0.6B-14B, four families) with six large open-weight judges (70B-122B) under one pipeline on ten benchmarks (64,824 closed-ended judgments per configuration). (1) On reference-guided verification, Phi-4 (14B) is equivalent to the strongest large judge, Qwen3.5-122B, within +/-0.5 points and significantly more accurate than the other five; accuracy saturates near 8-14B, and its quick verdict costs an estimated 9 to 32 times less. (2) Overthinking is domain-dependent and prompt-mediated: budget alone leaves accuracy unchanged for 11 of 13 judges. (3) Math-to-general gaps reach 38 points and stay at 8.5-12 even for the strongest judges (14B-122B). (4) On 1,600 human-annotated summaries, the top SLMs match or beat large judges in 25 of 30 comparisons, yet closed- and open-ended rankings diverge. (5) Debate degrades accuracy in every configuration; the top two judges hold aggregate accuracy within a point across six adversarial personas. (6) Judges rank students by solver accuracy, without lineage preference at the quick verdict. Reference-guided evaluation does not need large models, yet no single SLM dominates. Code, leaderboard, and pip package: https://github.com/anishh15/SLMJury
