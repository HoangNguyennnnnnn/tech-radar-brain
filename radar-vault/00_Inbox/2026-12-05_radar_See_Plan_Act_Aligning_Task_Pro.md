---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05569
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# See, Plan, Act: Aligning Task Progress and Action Execution in GUI Reinforcement Learning

> Nguồn: https://arxiv.org/abs/2612.05569 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05569v1 Announce Type: new 
Abstract: Reinforcement learning (RL) enables GUI agents to learn to complete multi-step tasks using binary task-completion rewards. However, in long-horizon GUI tasks, outcome-based GRPO can reinforce incorrect actions in successful rollouts and penalize useful steps in failed ones. Moreover, identical terminal rewards within a rollout group yield zero advantages. Although step-level process rewards provide finer feedback, auxiliary models add training overhead, and shared step advantages still assign identical credit to sound planning and faulty execution. We propose SPACE (See-Plan-Act Credit Assignment), a fine-grained credit assignment method that requires no additional evaluation models. It uses evidence from online rollouts (See) to assign credit across steps based on task progress (Plan) and calibrate action updates using visual execution feedback within each step (Act). Trained on 844 GUI tasks that we construct with executable state checks and evaluated across four interactive mobile benchmarks, SPACE stabilizes RL training at 4B and improves average task success over GRPO by 14.3 and 5.7 percentage points at 4B and 9B, respectively. At 9B, it exceeds the reported performance of all compared models across the four benchmarks. Code and training data are available at https://github.com/lrandirene/SPACE-GUI.
