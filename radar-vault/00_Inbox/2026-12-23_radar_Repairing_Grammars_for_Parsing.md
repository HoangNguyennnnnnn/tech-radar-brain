---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32514
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Repairing Grammars for Parsing and Producing

> Nguồn: https://arxiv.org/abs/2612.32514 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32514v1 Announce Type: new 
Abstract: Grammar-based software testing is a widely used technique to test systems with complex input formats, as long as a high-quality grammar is available. In practice, grammars are difficult to write, and inferred grammars are rarely perfect: grammars inferred from examples are often under-approximate, leading to poor coverage; grammars inferred from code can be over-approximate, increasing the risk of generating invalid inputs; finally, grammars generated from natural language specifications can be incomplete or incorrect. In this work, we present a novel approach for automated grammar repair, predicated on a key insight that a grammar serves a dual role; namely, it should be able to parse inputs and also produce inputs a system accepts. In our work, we treat violations along either of these axes as grammar faults, and propose a two-phase repair technique which loosens the grammar to improve parsing, and tightens the grammar to restrict producing. We take inspiration from spectrum-based fault localization techniques to rank suspicious rules and nonterminals in the grammars. On the real-world faults, repair closes 73% of the F1 gap to the developers' fixed grammars. Used for grammar-based fuzzing under a fixed time budget that includes the repair, the repaired grammars move input acceptance and coverage toward those of the fixed grammars.
