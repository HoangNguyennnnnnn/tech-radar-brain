---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33683
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ConC\'on -- Concolic Consistency Analysis under Uncertainty

> Nguồn: https://arxiv.org/abs/2612.33683 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33683v1 Announce Type: new 
Abstract: Engineers of cyber-physical systems describe one system with models of several disciplines and design it in the presence of uncertainty, such as a manufacturing tolerance or an open design decision. They need to know for which assignments of values to the uncertain attributes (i.e., realizations) each consistency constraint between the models holds. Existing approaches enumerate or sample the realizations or require engineers to restate the relations between the models in an analyzable form. In environments that propagate changes between the models automatically, however, these relations already exist as executable Consistency Preservation Rules (CPRs) and as constraints that an evaluator checks. In this paper, we present ConC\'on, which executes the unmodified CPRs and the evaluator concolically, with the uncertain attributes as symbolic inputs. Because CPRs react only to changes and do not establish the constraints, ConC\'on applies each realization as a change and also records the branch decisions of the evaluator. It reports regions of realizations, each with one verdict (holds or fails) per constraint and the condition that delimits the region. On two brake systems in the Vitruvius framework, the regions reproduced the verdicts of exhaustive enumeration on a grid and of 1791 further concrete executions between the grid points. Where many realizations share a path, ConC\'on needed few executions (3 executions and 0.8 s in a warm JVM for 4141 realizations, which enumeration covered in 373 s). On the second system, ConC\'on took longer than the enumeration of the grid, but derived where between the grid points the verdicts change.
