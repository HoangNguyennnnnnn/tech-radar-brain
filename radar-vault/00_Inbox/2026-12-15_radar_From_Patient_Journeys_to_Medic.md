---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17673
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# From Patient Journeys to Medical Evidence Graphs - Optimizing Clinical Question Answering with Structured Memory

> Nguồn: https://arxiv.org/abs/2612.17673 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17673v1 Announce Type: new 
Abstract: Medical research often requires reconstructing a patient's journey from unstructured clinical notes. The evidence is scattered across many notes, and it must be connected across diagnoses, treatments, and outcomes. Previous work like TRU-PULSE (arXiv:2611.36310) answers such questions with an agentic system made of two agents. A Search agent finds candidate patients, and a Research agent reads their notes and writes an answer with citations. However, the system starts from scratch for every question. We add a structured memory to this system. The system first answers a set of related warm-up questions. During these, the Research agent runs in a new scribe mode and records what it found. It writes four kinds of memory: notes, patients, cohorts, and past investigations. Each memory is linked to the clinical notes it came from. When a new question arrives, the system reads memory first. It searches the original notes only for evidence that memory lacks. On population questions with verified patient lists from the Patient Journey Insight Benchmark, memory raised patient-level F1 from 0.489 to 0.585. It also cut median answer time by 61% and token use by 63%. Memory also reduced answer time and token use on a synthetic dataset of 321 patients and the LongHealth clinical QA benchmark compared to the original Search-Research system, all while maintaining the overall accuracy of the synthesized answer.
