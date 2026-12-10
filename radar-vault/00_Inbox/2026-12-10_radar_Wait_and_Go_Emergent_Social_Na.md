---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14572
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Wait and Go: Emergent Social Navigation Learned from Unrendered Crowds

> Nguồn: https://arxiv.org/abs/2612.14572 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14572v1 Announce Type: new 
Abstract: Safe navigation among people is a long-standing challenge for mobile robots, but training reinforcement-learning policies in human-populated environments requires crowd simulation that is either costly to render or too simplistic to transfer. We show that it is possible to achieve strong human-aware navigation behaviour by finetuning a pretrained, map-less point-goal agent inside a fast 2D crowd simulator synchronized with a 3D scene, such that pedestrians are perceived only through the agent's range sensor and a dedicated crowd encoder trained from scratch. The human-aware behaviour of our agent is fully emergent from RL training in simulation alone, carried out in a crowd simulation populated with pedestrian behaviours such as waypoint chaining, idling, and group formation, which we generate procedurally from the navigation mesh of each scene rather than handcraft per environment. Expanding the social capabilities of the base agent was also enabled by extending the agent's input modalities and its action space with an explicit wait action, without degrading the base navigation skills. Results in simulation show strong navigation and human compliant behaviour. We deploy the policy on a differential-drive service robot and evaluate it in three in-situ studies, including a user study with 24 participants. The policy matches its baseline's navigation performance while key social navigation behaviours emerge like yielding instead of rerouting at blocked doorways, or slowing down at blind intersections.
