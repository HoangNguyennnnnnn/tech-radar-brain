---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18131
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# VENOM: A Persistent Embodied Agent with Continuous Presence, Multi-Horizon Tasks, and Evidence-Preserving Memory

> Nguồn: https://arxiv.org/abs/2612.18131 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18131v1 Announce Type: new 
Abstract: Embodied agents that run over extended periods face overlapping perception, live user interruptions, ongoing physical actions, and delayed commitments on one timeline. Keeping a process alive is not enough in this setting. Mid-route corrections should replace only the affected step without dropping the broader goal. Late hardware callbacks must not overwrite newer state, and past observations should guide decisions without being treated as current facts. We present VENOM, a persistent embodied agent built on a multi-brain runtime that coordinates continuous perception, full-duplex dialogue, multi-horizon task management, and incremental memory over shared state. Selective content and event subscriptions keep sensing and interaction concurrent without invoking models at raw sensor frame rates. A unified action protocol dispatches bounded executions across registered devices under an independent watchdog. For work control, VENOM separates standing Duties, finite Missions, prospective Reminders, and bounded Tasks. This separation supports scoped revision and isolates active state from late returns of canceled work. In parallel, an asynchronous memory service organizes raw timelines into episodic, person, object, and revisable semantic records that keep timestamps, speaker attribution, and visual evidence intact. We also define a trajectory-grounded evaluation protocol independent of internal module designs. Each closed-loop episode combines initial history, continuing responsibilities, online requests, and environmental events. Scoring measures request accuracy, conditional and timed fulfillment, verified goal progress, memory use, and truthful reporting as separate axes.
