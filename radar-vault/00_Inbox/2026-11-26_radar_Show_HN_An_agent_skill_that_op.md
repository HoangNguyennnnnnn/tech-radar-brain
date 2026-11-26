---
type: rss-capture
created: 2026-11-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://chszlab.github.io/AgenticAlgorithmEngineering/
published: "Mon, 23 Nov 2026 14:02:15 +0000"
---

# Show HN: An agent skill that optimizes code with falsifiable hypotheses

> Nguồn: https://chszlab.github.io/AgenticAlgorithmEngineering/ · 📅 Mon, 23 Nov 2026 14:02:15 +0000

Hi all, I am a professor in algorithm engineering. In our field we use a method of falsifiable hypothesis testing to improve algorithms. More precisely, this is a cycle consisting of designing an algorithm, analyzing the algorithm, then implementing it and lastly testing it using experiments on real-world instances which leads to designing new algorithms based on the current observations. We put this methodology into an AI skill which runs in an infinite loop. This skill first creates a performance profile, then produces a hypothesis which is implemented and tested automatically using an AI agent. If the change improved the performance and tests negotiated with the user verify it, the change is kept, if not it is discarded. Everything is tracked via version control. Part of the output is a pdf report which documents all the code changes and progress over time as well as individual patches to only merge specific patches if one chooses to do so. Moreover, this comes with a knowledge-base in which we collect global optimization knowledge, thereby improving the skill over time. We ran this on a wide range of public code bases, e.g. our KaHIP graph partitioning toolkit, which improved running time by 3.9x, or our VieCut minimum cut solver, where the skill improved the running time of the system by 8.9x; I do believe the skill is very easy to use and hence am sharing this here. Let me know what you think! 
 Comments URL: https://news.ycombinator.com/item?id=50611593 
 Points: 90 
 # Comments: 10
