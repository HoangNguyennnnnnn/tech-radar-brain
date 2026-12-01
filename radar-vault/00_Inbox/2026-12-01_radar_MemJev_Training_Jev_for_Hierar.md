---
type: rss-capture
created: 2026-12-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.35688
published: "Tue, 01 Dec 2026 00:00:00 -0500"
---

# MemJev: Training Jev for Hierarchical Action Policy with Recurrent Visual Memory

> Nguồn: https://arxiv.org/abs/2611.35688 · 📅 Tue, 01 Dec 2026 00:00:00 -0500

arXiv:2611.35688v1 Announce Type: new 
Abstract: History-dependent embodied tasks require robots to remember past observations when choosing the next subgoal and target object. Once such a decision is made, a pretrained action policy can execute it from the current observation without retraining. The remaining challenge is to maintain and efficiently query a compact representation of the growing visual history at bounded cost. We present MemJev, a high-level memory system built on an open-source vision-language variant of Jev, a decision-making model. We train it to keep the visual history in a fixed-size recurrent state, and it scores candidate subgoals and objects in a single forward pass. Decision questions read temporary copies of this state alongside recent frames, keeping persistent history separate from decision queries. With fixed recent-window and candidate budgets, history storage and history-dependent computation per decision remain bounded independently of episode length. We train the model on decision questions and memory questions derived from RoboMME demonstrations. Across all 16 RoboMME tasks with a frozen low-level policy, MemJev achieves 57.3% mean success over three seeds, compared with 33.8% for Qwen-VL subgoals and 42.5% for MemER under the same policy and test episodes, while taking a median of 158 ms per decision, against more than 1 s for both methods, and keeping the history in a fixed-size memory as the episode grows longer.
