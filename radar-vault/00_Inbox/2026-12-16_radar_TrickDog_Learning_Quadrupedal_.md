---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.20170
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# TrickDog: Learning Quadrupedal Skateboarding Tricks via Interaction-Gated Reference Progress

> Nguồn: https://arxiv.org/abs/2612.20170 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.20170v1 Announce Type: new 
Abstract: We aim to enable a quadrupedal robot to perform skateboarding tricks such as manuals, beyond basic maneuvers such as glide and push. Since tricks require poses and contacts in a prescribed order that is hard to specify through rewards alone, we imitate the pose and contact patterns of reference motions. In standard motion imitation, however, brief contact transitions can be diluted in a weighted sum of rewards, and the reference can advance even when contacts are wrong. We hypothesize that using whether each foot's contact target and the board state match the reference as an additional progress condition reproduces the required contact patterns and board states more accurately, and that this condition can be estimated from proprioception alone for real-world deployment. Our framework (1) obtains references from generated videos of skateboarding dogs, (2) gates reference progress with an interaction gate on contact targets and board state, and (3) estimates this gate on the real robot with GateNet as a continuous gate, with two-step training that fine-tunes the policy to the estimate. In simulation, time-based progress reproduced 21.5% of reference ground contacts, versus 98.7% for ours. On a real Unitree A1, both the continuous gate and two-step training were needed for stable push, and the robot performed glide, push, tail manual, and nose manual without foot contact sensors or external sensing.
