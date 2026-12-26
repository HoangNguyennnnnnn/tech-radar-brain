---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2511.06804
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models

> Nguồn: https://arxiv.org/abs/2511.06804 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2511.06804v2 Announce Type: replace-cross 
Abstract: Traffic simulation is an established tool for evaluating transportation interventions, yet platforms such as Simulation of Urban MObility (SUMO) remain confined to domain experts. Large Language Model (LLM) integrations lower this barrier through natural-language commands, but they automate SUMO operation rather than support the decision process of urban stakeholders, which requires translating an abstract policy objective into a valid scenario, comparing alternatives, and interpreting outcomes. We present AgentSUMO, an open-source agentic framework that turns SUMO into a decision-support workflow through natural-language dialogue and direct map interaction. A reasoning layer governed by an Interactive Planning Protocol (IPP) identifies missing parameters and clarifies them with the user before any tool runs. An execution layer integrates simulation, result storage, and configuration editing under the Model Context Protocol. An interaction layer provides geospatial visualization, simulation replay, and database-driven scenario comparison. Two ablation studies on Seoul and Manhattan networks evaluate these design choices. With the IPP, the agent sought clarification in all 20 sessions. Without it, the agent never asked and assumed defaults, in one session simulating an 80% electric vehicle share against an intended 30%. SQLite-backed queries answered 95% of human-verified questions on simulation results, versus 35 to 40% for file access. In a case study of post-event traffic near Madison Square Garden, the agent translated an open-ended congestion goal into a comparison of signal-control policies. Green Wave improved vehicle, corridor, and network indicators, while Webster improved the network mean but raised corridor density by 24%. These results indicate that the reliability of LLM-mediated simulation depends on architectural design, not on the language model alone.
