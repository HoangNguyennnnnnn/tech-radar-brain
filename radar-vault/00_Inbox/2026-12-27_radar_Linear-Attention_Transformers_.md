---
type: rss-capture
created: 2026-12-27
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.39772
published: "Sat, 26 Dec 2026 00:00:00 -0500"
---

# Linear-Attention Transformers Are Turing Complete: A Machine-Checked Proof in Lean 4

> Nguồn: https://arxiv.org/abs/2612.39772 · 📅 Sat, 26 Dec 2026 00:00:00 -0500

arXiv:2612.39772v1 Announce Type: new 
Abstract: Linear attention replaces the softmax of a transformer with a dot product, so the whole past fits in a fixed-size state matrix. Recent production models use it in most of their layers. We ask whether such a model can carry out any computation, and prove in Lean 4 that it can. For every partial recursive function f, there is one fixed transformer with a single layer that, given the prompt bos a^n and greedy chain-of-thought decoding over exact rational numbers, halts exactly when f(n) is defined and then outputs f(n) in unary. This holds for vanilla linear attention, normalized linear attention and the delta rule, and halting is undecidable for all three. The proof simulates counter machines one token per step: the last token carries the machine's label, and the attention state holds its counters. A Lean proof of Minsky's theorem links counter machines to the partial recursive functions, and all proofs use only Lean's standard axioms. With fixed precision the same models accept only regular languages, so precision is the resource that must grow. Our constructions need O(log t) bits after t tokens for vanilla and normalized attention, and O(t) bits for the delta rule. We compare the model part by part with deployed linear-attention models and with earlier proofs, and we read unbounded precision as an idealization of competence rather than a defect of the result.
