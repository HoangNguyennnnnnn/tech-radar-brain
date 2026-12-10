---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14151
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# From a Rider's Manual to Riding Like a Pro: Skill-Retaining Reinforcement Learning for a Humanoid on a Self-Balancing Wheel

> Nguồn: https://arxiv.org/abs/2612.14151 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14151v1 Announce Type: new 
Abstract: Can a humanoid learn to ride a self-balancing wheel the way a person does: from a few vague rules in a manual, through supervised practice, to riding like a pro? The rider never commands the wheel; it leans to move and twists its hips to turn. We write the manual as goal and failure predicates, a safe set, and sign rules, and pose each new skill as a constrained problem: improve it while every earlier skill keeps its certificate. Earned-Authority Apprenticeship gives a residual policy more authority over a manual-based prior one tier at a time and keeps a checkpoint only when fresh episodes certify the earlier skills; we prove that kept checkpoints retain them with probability at least $1-\delta$. In MuJoCo, practice turns a prior that completes no turn into a rider with at least 87% turn and 90% polygon success, a navigation layer added without retraining raises held-out maze and park success from 17% to 91%, and with an earned posture schedule the rider keeps a quarter of the pro crouch, finishing 9 of 10 polygons without a fall, but does not hold half of it. The retention filter has not yet been run, and all results are single-seed simulation. Videos and interactive demonstrations are at https://aliarb.github.io/humanoid-ride/.
