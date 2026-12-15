---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17398
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# Auditing Semantic Fidelity in Autonomous Formalisation: Evidence from Anthropic's Lean Mechanisation of Fermat's Last Theorem

> Nguồn: https://arxiv.org/abs/2612.17398 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17398v1 Announce Type: new 
Abstract: Large-scale autonomous formalisation raises an assurance question beyond proof correctness: whether intermediate formal objects represent the mathematics they are intended to capture. We present a semantic-fidelity audit of selected declarations from Anthropic's Lean formalisation of Fermat's Last Theorem. After two exploratory cases developed the protocol, we froze it and applied it prospectively to three further pilots and a fixed-seed, heuristic-stratified extension of 40 anchor declarations. The audit examines statement, assumption, definitional, bridge, and use fidelity.
All 45 cases in the frozen primary record were below severity 2. Among the 40 extension cases, 33 were N/0 and seven received historical severity 1, mostly for legibility, provenance, or interface presentation rather than established semantic mismatch. Claude reassessed ten extension cases with primary classifications withheld but semantic contracts shared; Google Gemini then reassessed the same ten with both earlier label sets withheld. At the severity-2 threshold, primary-Claude agreement was 9/10, primary-Gemini 10/10, Claude-Gemini 9/10, and all three agreed in 9/10 cases. Audit 12 was the sole threshold disagreement: the primary audit and Gemini rated an unused absolute-irreducibility premise A/1, whereas Claude rated it A/2. No workflow identified a severity-3-or-4 discrepancy.
The cross-provider reassessment reduces one organisational-independence concern but remains contract-shared and author-supervised rather than independent human replication. Gemini's treatment of historical severity-1 representation/provenance cases supports separating auxiliary legibility and provenance observations from semantic severity. This methodological case study has no independently fixed material-positive control, so we report case-level calibration rather than prevalence, sensitivity, or false-negative rates.
