---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.34104
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Runtime Test Adequacy for ML-Enabled Systems in Test-Based Behavior Vector Spaces

> Nguồn: https://arxiv.org/abs/2612.34104 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.34104v1 Announce Type: new 
Abstract: Machine learning(ML)-enabled systems such as autonomous driving systems(ADSs) are tested largely in simulation, but no test suite covers every situation, so in operation the system meets situations that its tests never reached. A safety case must trace its evidence, so operation needs runtime test adequacy, the adequacy of the test suite for the situation the system is in. Existing coverage criteria measure the whole suite, or they measure the current input against training data or prior inputs, so none tells how the tests near the current situation ended. We build a test-based behavior vector space from hidden states(HBVS), whose points are the states that the suite executed with their test outcomes, and judge each operational window as untested, tested-passing, tested-mixed, or tested-failing. On the InterFuser ADS in CARLA, windows judged tested-passing failed at 0.24% against a base rate of 5.34%, and lane departures were mostly judged untested. Interaction failures stayed tested-mixed, and 27 of the 39 tested ones ran with a perception value wrong for the ego. We plan a space that separates failures by combining the hidden state with information absent from it, and tests that target untested and tested-mixed situations.
