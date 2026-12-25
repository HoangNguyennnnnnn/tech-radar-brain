---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.39996
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# TScert: Foundational Type-Safety Verification for Strict TypeScript

> Nguồn: https://arxiv.org/abs/2612.39996 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.39996v1 Announce Type: cross 
Abstract: TypeScript's type checker intentionally admits unsound patterns (any, unchecked type assertions, covariant mutable arrays, bivariant methods, unchecked indexed reads), so tsc --strict-accepted programs can yield undefined at a string type or throw TypeError at runtime. We present TScert, an independent, foundational verifier for strict TypeScript backed by a mechanized operational calculus and soundness proof in Lean 4.
TScert separates untrusted proposal synthesis from proved checking: a front end built on TypeScript's compiler API desugars strict TypeScript into a core AST; Lean synthesizes untrusted types, call footprints, generic instantiations and loop-head invariants; and a single forward pass validates every control-flow node and edge against proved rules. The headline theorem, unitAccepted_sound, proved with zero sorry and zero project axioms (over 240 kLOC of Lean 4), states that every verification unit accepted by the verifier's CLI never gets stuck and satisfies its declared return, footprint and postcondition contracts under conforming inputs. Every remaining assumption (parsing, lowering, ECMA-262 correspondence, audited library specifications, cache replay) is enumerated in an explicit trust surface and guarded by adversarial tests.
At release v1.1.0, TScert verifies 100% of the verifiable code in its own front end (46,690 LOC, 1,155 top-level functions, 25,656 of 25,656 statements), isolating runtime reflection and process hooks in four audited host-boundary wrappers (504 LOC). In an experimental effect-polymorphic mode, whose ten rules are mechanized in an idealized heap model and kept separate from the headline theorem, TScert verifies all 12 library modules (9,669 LOC) of the Pretext text-layout library with every array read proved in bounds, and uncovers two upstream out-of-bounds bugs, reproduced under Node.
