---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02818
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Too Many Digits? A Test of False Precision in Language-Model Calculations

> Nguồn: https://arxiv.org/abs/2612.02818 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02818v1 Announce Type: new 
Abstract: A calculation can be numerically correct and still report more digits than its measured inputs justify. We tested this false precision on 180 calculations from six task families. Three language models answered each task under a neutral prompt, a lab-report prompt, and a prompt asking for the significant-figure rules, yielding 4860 responses. After recovering unambiguous JSON answers from surrounding text, false precision occurred in 32.4% to 43.9% of neutral responses across models, although 1619 of 1620 neutral answers were numerically correct. Both instructions reduced false precision by at least 32.2 percentage points in every model, even when unresolved responses were scored against the instruction. Under strict JSON parsing, only 20 of Claude Haiku 5.5's 1620 responses were scorable, and a JSON schema raised strict coverage to 90 of 90 in a follow-up. In a separate two-model control, neutral prompts elicited more false precision in plain decimal notation than in scientific notation.
