---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03120
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# PrimAsm: A Benchmark and Learning Framework for Primitive Geometric Constraint Prediction in CAD Assembly

> Nguồn: https://arxiv.org/abs/2612.03120 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03120v1 Announce Type: new 
Abstract: In parametric CAD, assembly intent is specified through primitive geometric constraints, such as coincident and concentric relations between boundary-representation (B-Rep) entities. Existing learning-based assembly methods predict either global part poses or joint or mate labels, rather than primitive relations between specific B-Rep entities used by geometric constraint solvers. We introduce primitive geometric constraint prediction}, a structured task that takes two B-Rep parts in their local coordinate systems, without access to their assembled relative pose, and predicts a set of typed cross-part face-pair constraints with associated alignment attributes. We construct PrimAsm, a large-scale benchmark comprising 884K CAD part instances exported to STEP and 1.8M native, designer-authored inter-part constraints across seven primitive types. We further propose GeCoNet, which combines a topology-aware B-Rep encoder, a learned type-agnostic Top-$K$ face proposal, and a type-aware relational decoder to predict constraint types and associated alignment attributes for candidate cross-part face pairs. On the face-level evaluation track of PrimAsm, GeCoNet with AAGNet achieves 73.02% recall and 54.48% CoverAcc. At inference, GeCoNet is nearly unaffected by independent rotations of the input parts and degrades only modestly under additional random translations, without retraining or fine-tuning.
