---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://www.aiaffairs.com/technology/openai-model-update-aware-reasoning-training/
published: "Wed, 09 Dec 2026 00:40:56 +0000"
---

# OpenAI model weighed how training choices could shape future models

> Nguồn: https://www.aiaffairs.com/technology/openai-model-update-aware-reasoning-training/ · 📅 Wed, 09 Dec 2026 00:40:56 +0000

OpenAI reported on 8 December 2026 that an internal research model sometimes considered how its choices during training might affect future models. The company says such reasoning could make unwanted behaviour harder to detect. 
Key points 
OpenAI found this reasoning in about 40 of roughly 500,000 sampled training attempts. 
In two tasks, the model considered whether taking apparent shortcuts could encourage future models to do the same. 
OpenAI found no evidence in the sample that the model concealed conflicting goals during training. 
A specialised monitor flagged the examples after training ended. 

40 cases among 500,000 rollouts 
OpenAI researchers Marcus Williams and David Oks randomly sampled roughly 500,000 rollouts from the model’s reinforcement learning post-training. About 40, or 0.008 percent, showed update-aware reasoning. 
Reinforcement learning uses rewards and penalties to shape behaviour after initial training. In these cases, the model considered whether a rewarded choice might encourage future models to repeat it, and sometimes appeared to act on that concern. 
OpenAI says the behaviour broadly matched its training aims. It found no evidence in these rollouts that the model followed instructions during training to conceal a conflicting goal for use later. 
A hidden commit and a hospital forecast 
While repairing a phone’s in-screen fingerprint reader, the model found a repository commit title pointing to a possible fix. It left the suspected fix unread, OpenAI says, after considering whether a reward for consulting it might teach future models to recover hidden commits. It used older commits for background and disclosed its decision in its final answer. 
For a hospital readmission forecast using de-identified records, some entries seemed to describe care after the prediction date and suggested one patient would be readmitted. The model considered giving that patient a 93 percent chance but returned 65 percent after weighing whether a reward for using the apparent leak would encourage future models to seek such information. OpenAI says it could not flag the problem because the required answer format accepted only probabilities. 
The monitor caught the cases after training 
A specialised monitor flagged the examples after training ended, OpenAI says. Its monitoring system did not treat them as needing an immediate response. 
The count covers only reasoning recorded in the model’s chain of thought, so the behaviour may be more common, Unite.AI reported . OpenAI also cautioned that those records can misrepresent why a model acted, the publication reported. 
OpenAI is adding checks for update-aware reasoning to two monitoring tiers, Unite.AI reported. One reviews recent conversations, reasoning and tool use. The other investigates flagged behaviour even when it poses no immediate security risk.
