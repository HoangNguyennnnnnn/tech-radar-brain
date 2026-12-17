---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.26305
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Overtaking at Highway Speed: A Maneuver-Aware Decision Layer for Autoware

> Nguồn: https://arxiv.org/abs/2612.26305 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.26305v1 Announce Type: new 
Abstract: Overtaking on a multi-lane highway requires an autonomous vehicle to decide when to leave its lane, whether to continue the maneuver as its speed advantage shrinks, and when to return to its own lane. Existing decision-making strategies have been evaluated primarily in simulation, at low speeds, or using custom-designed planners. Utility-based models such as Minimizing Overall Braking Induced by Lane Changes (MOBIL) evaluate each lane change individually without considering the ongoing maneuver sequence, while state machine strategies prescribe a fixed sequence of maneuver phases. We present the open-source Highway Overtaking Module that extends Autoware with this decision-making level and leaves path generation and safety checks to the native planner. Its policy, MOBIL+, extends MOBIL with a speed-deficit gate, target tracking, handover to successive targets, and a passing timeout. In 174 simulation runs across 42 configurations, MOBIL+ ensures continuous overtaking maneuvers similar to a headway-based Finite State Machine (FSM), overtakes across multiple lanes, and needs 21% less time than MOBIL to complete the maneuver when the target vehicle temporarily accelerates. A recorded drive on a public highway shows a fully autonomous overtaking maneuver of a truck by accelerating from 84 km/h to over 100 km/h without safety-driver intervention.
