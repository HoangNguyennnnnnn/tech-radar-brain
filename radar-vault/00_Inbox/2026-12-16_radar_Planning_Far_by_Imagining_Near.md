---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20149
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Planning Far by Imagining Near: Long-Horizon Control with Short-Horizon World Models

> Nguồn: https://arxiv.org/abs/2612.20149 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20149v1 Announce Type: new 
Abstract: We introduce Trajectory Prior World Model (TP-WM), a framework that learns which intermediate visual goals to pursue. Long-horizon planning with world models is expensive and error-prone, while short-horizon planning can miss the steps needed to reach distant goals. Instead of predicting an entire trajectory, our approach learns a denoising prior that imagines an intermediate subgoal and future keyframes from the current observation and goal image. The same prior serves two purposes. During training, it improves the visual representations learned by an action-conditioned world model. During execution, it proposes subgoals that guide short-horizon action planning. By repeatedly updating these subgoals from new observations, the model can plan toward distant goals without knowing how long the task will take. Experiments across three navigation and manipulation benchmarks show 70.3% average success, compared with 55.1% for the strongest baseline. With only four to five demonstrations per task, our approach achieves 59.5-75.6% success on two full-episode manipulation benchmarks, substantially outperforming goal-conditioned behavior cloning (35.6-35.7%). Although the model is never shown recovery examples during adaptation, we observe it regrasping an object dropped during execution. These results suggest that learning to imagine intermediate goals can enable long-horizon behavior from short-horizon world models.
