---
type: rss-capture
created: 2026-12-05
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.05687
published: "Fri, 04 Dec 2026 00:00:00 -0500"
---

# Search Pathology Diagnosis for Automated Discovery

> Nguồn: https://arxiv.org/abs/2612.05687 · 📅 Fri, 04 Dec 2026 00:00:00 -0500

arXiv:2612.05687v1 Announce Type: new 
Abstract: Automated Discovery Systems (ADSes) search for solution artifacts that optimize a task-specific metric. They are usually compared on the score of their best artifact, which reveals little about pathologies in the search. Reading the search trace can motivate targeted fixes and explain whether a change helped. We therefore introduce the provenance hypergraph, a system-agnostic abstraction for ADS search traces. A node is a generated solution; a directed hyperedge points from a set of prior solutions to the new solution they could have influenced. On this hypergraph, we define detectors that locate and count two search pathologies: redundant rediscovery (RR), an exploration failure, and poorly grounded next steps (PGNS), an exploitation failure. We release five meta-evaluation datasets for grading detector implementations, and nanodiscover, an open re-implementation of TTT-Discover. On the Erd\H{o}s minimum overlap problem, the detector readings helped us design a memory intervention that reaches the baseline's final score with 28% fewer solutions on the mean curve of three runs, and diagnose a second intervention that failed.
