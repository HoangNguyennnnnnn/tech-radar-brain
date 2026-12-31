---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47702
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# Second Nature: Consolidating Experience and Reasoning into the Habits of a Robot-Use Agent

> Nguồn: https://arxiv.org/abs/2612.47702 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.47702v1 Announce Type: new 
Abstract: Explicit reasoning helps robot-use agents adapt to new instructions, but reasoning before every action makes even familiar tasks slow. We introduce Second Nature, a framework that combines two modes of robotic control in a single model. The agent practices in thinking mode, reasoning through each action, and consolidates its own successful experience into a fast habitual mode that acts without explicit reasoning. At deployment, the agent acts in habitual mode and switches to deliberate mode when a behavioral monitor detects signs of failure. Successful episodes, including those rescued by deliberation, feed the next round of consolidation so the agent can learn to handle similar situations by habit. On familiar LIBERO tasks, the habitual mode achieves 84.7\% success (vs.\ 83.7\% with full reasoning) and a $15\times$ speedup in median episode time. We find that the same practice that makes a skill second nature can also make it harder to set aside when goals change. This suggests that a central role of deliberation is to recognize when a familiar situation calls for a different response. Our code will be opensourced at https://github.com/NorwegianSmokedSalmon/Second-Nature
