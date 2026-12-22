---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30343
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Factored Q-Chunking

> Nguồn: https://arxiv.org/abs/2612.30343 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30343v1 Announce Type: new 
Abstract: Reinforcement learning (RL) from demonstrations can teach robots long-horizon manipulation skills despite sparse rewards. Q-chunking, a simple and effective recipe for this setting, has the policy output a short sequence (a chunk) of future actions and scores the whole chunk with one critic. However, it commits every joint of the robot to the same chunk, even though many robots combine parts that act on different time scales, such as a mobile base carrying two arms, or an arm carrying a dexterous hand. Letting some joints re-plan mid-chunk breaks value learning, because a critic over the full chunk then scores actions that are never executed. We propose Factored Q-Chunking (FQC), which commits a slow part of the action for the full chunk, re-plans a fast part halfway through, and gives each part its own critic that scores exactly the actions that part executes. FQC selects actions by ranking candidates with these critics; since ranking is itself the largest single step over released Q-chunking, we compare with a single critic that ranks the same candidates. Against it, FQC improves online fine-tuning on DexJoCo (arm and hand; pooled success 0.231 to 0.327), is on par on BiGym (base and two arms; 0.440 and 0.480), and succeeds in 40 of 60 episodes against 28 on a real humanoid arm with a dexterous hand. Ablations show that matching each critic to what is actually executed is essential.
