---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32176
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# DISA: A Depth-Indexed Safety Audit for Looped Language Models

> Nguồn: https://arxiv.org/abs/2612.32176 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32176v1 Announce Type: new 
Abstract: Looped language models reuse a weight-tied block across recurrent steps, so the loop count $d$ is an inference-time knob that also moves safety behaviour. Prior work shows that refusal degrades under fewer loops and that jailbreak success varies with depth, but compares each depth against one reference direction and within one architecture. We introduce \textbf{DISA} (Depth-Indexed Safety Audit), a single protocol that reads the same depth-indexed hidden-state trace through a geometric probe, a granularity probe, and a causal-proxy audit, and apply it to three structurally distinct looped families (full-stack \ourmodel{}, prelude--core--coda \raven{}, and non-uniform-slice \sensenova{}-Loop-9B) over native and extrapolated depth ranges. The harm direction rotates in two stages and freezes only after several extrapolated loops; fine-grained minimal-pair decodability is architecture-dependent and does not collapse once pairs are kept intact across folds; and the teacher-forced refusal margin can move opposite to free-running attack success---a state transplant raises the margin by $3.07$ nats while raising ASR from $24\%$ to $41\%$---and is otherwise a coarse proxy at best, freezing or inverting while behaviour changes.
