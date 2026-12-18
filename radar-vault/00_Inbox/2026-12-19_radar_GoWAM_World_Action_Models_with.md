---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28160
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# GoWAM: World Action Models with Subgoal Imagination

> Nguồn: https://arxiv.org/abs/2612.28160 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28160v1 Announce Type: new 
Abstract: World Action Models (WAMs) jointly predict future visual dynamics and robot actions, offering a promising paradigm for robotic manipulation. However, predicting how the environment evolves does not necessarily indicate what state the robot should reach to complete its current subtask, limiting progress awareness in long-horizon tasks. We propose GoWAM, a goal-aware World Action Model that introduces subgoal imagination to guide long-horizon action learning. By jointly predicting short-horizon future frames and subtask completion states, GoWAM complements local dynamics prediction with goal-directed visual supervision. We further incorporate subtask-structured historical memory to capture task progress and joint video--action self-distillation to transfer memory-conditioned knowledge to a memory-free student, enabling efficient action prediction without historical memory or video rollout at inference. Experiments on LIBERO-Plus and RoboDojo demonstrate competitive performance without prior robot-data pretraining, including an average score of 10.64 on RoboDojo. Across three real-world manipulation tasks, GoWAM achieves 90% overall success. Notably, on a challenging 20-subtask handbag-packing task involving deformable objects, GoWAM outperforms the robot-data-pretrained $\pi_{0.5}$ by 50 percentage points in success rate.
