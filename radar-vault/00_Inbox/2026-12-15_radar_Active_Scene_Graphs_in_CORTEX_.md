---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17694
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Active Scene Graphs in CORTEX: a probabilistic cognitive architecture designed around active inference

> Nguồn: https://arxiv.org/abs/2612.17694 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17694v1 Announce Type: new 
Abstract: Scene graphs are a common representation of the environment for mobile robots, but the graph is usually a record that perception writes and planning reads: it rarely states how uncertain its nodes are, and it does not act to make them less so. We present the Active Scene Graph, in which the shared working memory of our CORTEX cognitive architecture is rebuilt under active inference. Each node is the belief of a concept agent, which estimates the geometry of its instances by minimising free energy and publishes the view that would most reduce their uncertainty as an offer priced by its expected information, so that one controller ranks the offers of all concepts on one scale. Long-term memories of rooms and objects extend the graph beyond the sensor horizon, and the robot's sensor mounts are represented as beliefs in the same graph. In simulation, the offers of the room and door concepts lead the robot to build non-convex rooms from scratch and to lay out a three-room home from an empty memory, and a room it already knows is recalled instead of duplicated. On the physical robot, the offers of the objects move the robot from one object to the next, and errors injected into the mounts of its LiDARs are recovered from recordings of its ordinary driving. An audit against the design principle supports estimation and pricing by one principle, but finds the object agents over-confident, so their offers cannot yet be trusted to deliver the information they promise.
