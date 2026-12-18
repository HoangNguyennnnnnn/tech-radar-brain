---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28220
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# SelfLoop-RL: Separating Accuracy Gains from Token Savings in Looped Language Models

> Nguồn: https://arxiv.org/abs/2612.28220 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28220v1 Announce Type: new 
Abstract: Shorter reasoning traces can improve accuracy and reduce inference cost, but do these gains come from the same problems? We find that the problems driving accuracy gains are largely distinct from those driving token savings, and that a common evaluation practice obscures this split: reusing a baseline response to both group problems by budget exhaustion and score accuracy adds a within-baseline term that can reverse the apparent sign below the limit. We study this with SelfLoop-RL, which rewards shorter verified solutions at fixed recurrent depth. On MATH-500 at 4,096 tokens, an independent baseline anchor identifies 110 problems where Ouro-2.6B gains 18.64 percentage points; the other 390 provide 72% of tokens saved with a -0.13-point accuracy change. Overall gain is 4.0 points under sampling (0.8 to 4.0 across two greedy runs). At 16,384 tokens, the trained model uses 31.7% fewer tokens and scores 1.8 points lower. Updating only a recurrence adapter on a frozen Qwen4-35B-A3B backbone shows the converse: short-budget gains with little length change. Together, these results separate who gains, who saves tokens, and which gains survive larger budgets.
