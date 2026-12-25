---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40537
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Spec Decay in OpenSpec: An Empirical Study of Spec-Code Contradictions

> Nguồn: https://arxiv.org/abs/2612.40537 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40537v1 Announce Type: new 
Abstract: In spec-driven development (SDD), coding agents implement software from a specification of its intended behavior. In a recent study of SDD, practitioners report "spec decay": the code changes, but the specification does not. To our knowledge, no prior work has measured how often later changes contradict the specification. We study 257 OpenSpec repositories in Python, Java and TypeScript from the SpecMine dataset. A jury of three large language models links specification scenarios to the tests written in the same OpenSpec change, and we follow the resulting scenario-test pairs through the commit history. When a test is later edited, the jury judges whether the edit contradicts the scenario. To detect scenario-code contradictions, we run the original test of each pair on later versions of the code, and the jury judges whether a failure contradicts the scenario. In Python and TypeScript, the jury reports scenario-test contradictions in 10.1% of 2,258 pairs with a later test edit and scenario-code contradictions in 7.7% of 981 checked scenarios; in Java, it reports no scenario-test contradictions. Based on a manual check of 143 reported contradictions, we estimate that 61% of the scenario-test and 53% of the scenario-code contradictions are real. Of the pairs with a scenario-test contradiction, 69.8% still had an unchanged scenario at our data cutoff. Our results suggest that SDD tools should link scenarios to their tests and prompt developers to update a scenario in the same commit that contradicts it.
