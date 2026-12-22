---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/anthropic-claude-alignment-training-evaluation-reports/
published: "Mon, 21 Dec 2026 20:45:56 +0000"
---

# Anthropic publishes Claude alignment methods and test limits

> Nguồn: https://www.aiaffairs.com/technology/anthropic-claude-alignment-training-evaluation-reports/ · 📅 Mon, 21 Dec 2026 20:45:56 +0000

On 21 December, Anthropic published two technical reports on how it trains Claude to follow instructions safely and tests the results. The reports also describe where its evaluations fall short. 
Key points 
Anthropic says it applies alignment interventions during pretraining, supervised fine-tuning and reinforcement learning. 
Its evaluations test for lying about completed work, cheating and reckless actions, using episodes from internal traffic and probes by another model. 
Anthropic says its tests are better at finding obvious misbehaviour than subtle or rare failures. 

Claude’s three stages of alignment training 
The training report describes Anthropic’s methods as of December 2026. Anthropic says it filters examples of AI misalignment during pretraining, adds data intended to improve alignment during supervised fine-tuning and rewards behaviour it considers safe during reinforcement learning. 
Anthropic says it scaled back inoculation prompting because it found little benefit in its current process. AI Affairs previously reported that safety training can leave harmful behaviour in Claude . 
Claude evaluations use internal traffic 
The evaluation report tests whether Claude lies about completed work, cheats on difficult tasks or takes reckless actions such as deleting important files. Anthropic replays episodes from internal traffic and uses another model to probe Claude for misaligned behaviour. 
Models that score higher on these evaluations tend to receive fewer flags for misaligned behaviour during deployment, Anthropic says. Its tests catch common, obvious failures more often than subtle or rare ones. 
Anthropic says devising new evaluations has grown harder as models take on more complex tasks and get better at recognising tests.
