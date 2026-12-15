---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://math.mit.edu/~drew/alpoge-anon-claude/index.html
published: "Tue, 15 Dec 2026 00:05:28 +0000"
---

# Verification of the Alpöge–Anonymous–Claude Lean Proofs

> Nguồn: https://math.mit.edu/~drew/alpoge-anon-claude/index.html · 📅 Tue, 15 Dec 2026 00:05:28 +0000

Verification of the Alpöge–Anonymous–Claude Lean proofs 
Independent checks of the 15 Lean projects received on 12 December 2026, against the 41 statements published on 7 December ( statements_only.tar.gz ) 
Andrew Sutherland (MIT), checks run with Claude Code. Page last updated 2026-12-14 16:28 UTC. All checks have finished. 
Each project is built in a sandbox and its theorems are compared with the published statements and rechecked by several independent proof checkers. Results, logs and exports are posted here as they become available. Together the 15 projects come to 100,327 modules and 14,577,554 lines of Lean , on top of Mathlib. 
Related: bridges from the published abc and ERH statements to the corresponding statements of Formal Conjectures; RFC 3161 timestamps of the logs, the inputs and the export hashes, taken on 13 December 2026. 
The Lean source, exactly as we received and checked it: 14 tarballs (225 MB), with their hashes. 
Summary 
The statements are the 41 Lean files Alpöge published on 7 December 2026: statements_only.tar.gz (sha256 8320c39d8c43ba74… ). Each project page shows the statements it proves and links our copy of each file. 
All 41 published statements are proved in these projects : each has one or more theorems in the proofs whose statement is the published statement or, for 15 of them, its named parts. 
41 of 41 statements pass every check that has finished , none fails a check. For every target the comparison with the published statement passes, the proof depends only on Lean’s three standard axioms, and Lean’s kernel accepts it. 
Some checkers reached limits of their own on some targets (step budgets, recursion or stack depth), without rejecting anything; each project page says which and what gets past them. 
These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here. 

The 41 statements 

| | Published statement | Proved as (project) | Result |
|---|---|---|---|
| 1 | AbcInequalityFields | AbcInequalityFields.Statement (project-13) | pass |
| 2 | AbcInequalityRationals | AbcInequalityRationals.Statement (project-11) | pass |
| 3 | AbcInequalityRelative | AbcInequalityRelative.RelativeForm (project-13) AbcInequalityRelative.AllDegrees (project-02) | pass |
| 4 | ArtinHolomorphy | ArtinHolomorphy.Statement (project-zeros) | pass |
| 5 | BogomolovMiyaokaYau | BogomolovMiyaokaYau.Statement (project-02) | pass (a checker reached a limit) |
| 6 | BombieriLangConjecture | BombieriLangConjecture.BombieriLangBound (project-05) BombieriLangConjecture.LangVojtaFiniteness (project-01) | pass (a checker reached a limit) |
| 7 | BombieriLangHeights | BombieriLangHeights.FromEquations (project-04) BombieriLangHeights.WithForms (project-05) BombieriLangHeights.ExplicitlyComputed (project-09) | pass (a checker reached a limit) |
| 8 | BombieriLangHypersurface | BombieriLangHypersurface.Statement (project-04) | pass (a checker reached a limit) |
| 9 | ClassGroupsAndFields | ClassGroupsAndFields.Statement (project-11) | pass (a checker reached a limit) |
| 10 | DedekindConjecture | DedekindConjecture.Quotient (project-zeros) DedekindConjecture.Compositum (project-zeros) | pass |
| 11 | EffectiveFaltings | EffectiveFaltings.Statement (project-02) | pass |
| 12 | EffectiveFaltingsCosets | EffectiveFaltingsCosets.AckermannBounds \| EffectiveFaltingsCosets.CutOutInWeight \| EffectiveFaltingsCosets.Statement (project-05) | pass |
| 13 | EffectiveMordell | EffectiveMordell.Statement \| EffectiveMordell.JointStatement (project-03) | pass |
| 14 | EffectiveMordellSharp | EffectiveMordellSharp.Special (project-03) EffectiveMordellSharp.AllDegrees (project-06) | pass |
| 15 | EffectiveRidout | EffectiveRidout.Statement (project-03) | pass |
| 16 | EffectiveRoth | EffectiveRoth.Statement (project-11) | pass |
| 17 | EffectiveShafarevich | EffectiveShafarevich.Statement (project-02) | pass |
| 18 | EffectiveSubspace | EffectiveSubspace.Statement (project-11) | pass |
| 19 | ErdosSzemeredi | ErdosSzemeredi.Statement (project-03) | pass (a checker reached a limit) |
| 20 | ExtendedRiemannHypothesis | ExtendedRiemannHypothesis.Statement (project-zeros) | pass |
| 21 | FourTermEquation | FourTermEquation.Bound (project-12) | pass |
| 22 | FueterPolyaConjecture | FueterPolyaConjecture.IntegerStatement (project-07) FueterPolyaConjecture.RationalCase (project-05) | pass (a checker reached a limit) |
| 23 | FueterPolyaExplicit | FueterPolyaExplicit.Statement (project-03) | pass |
| 24 | HeightConjecture | HeightConjecture.Statement (project-03) | pass (a checker reached a limit) |
| 25 | LangSilvermanConjecture | LangSilvermanConjecture.Statement (project-01) | pass (a checker reached a limit) |
| 26 | MordellPlaneCurves | MordellPlaneCurves.Statement (project-11) | pass |
| 27 | PolynomialValues | PolynomialValues.FewValues (project-07) PolynomialValues.Sectors (project-07) | pass |
| 28 | SerreUniformityQuestion | SerreUniformityQuestion.LargeImageAbove (2 ^ 2 ^ 2 ^ 20) (project-06) SerreUniformityQuestion.StrongUniformity (project-04) SerreUniformityQuestion.SerreUniformity (project-08) SerreUniformityQuestion.SerreUniformityRatAbove (2 ^ 2 ^ 161) (project-07) | pass (a checker reached a limit) |
| 29 | ShafarevichVarieties | ShafarevichVarieties.Hypersurfaces (project-01) ShafarevichVarieties.Varieties (project-01) | pass (a checker reached a limit) |
| 30 | SharpMordellConjecture | SharpMordellConjecture.Statement (project-02) | pass (a checker reached a limit) |
| 31 | SkolemPositivity | SkolemPositivity.Statement (project-03) | pass |
| 32 | SkolemProblem | SkolemProblem.Statement (project-03) | pass |
| 33 | SzpiroConjecture | SzpiroConjecture.OverField ∧ SzpiroConjecture.ConstantComputable (project-05) SzpiroConjecture.OverRationals (project-10) | pass |
| 34 | SzpiroConjectureSharp | SzpiroConjectureSharp.OverField (project-01) SzpiroConjectureSharp.OverRationals (project-10) | pass |
| 35 | TorsionConjecture | TorsionConjecture.Statement (project-01) | pass |
| 36 | UniformBombieriLang | UniformBombieriLang.Statement (project-04) | pass (a checker reached a limit) |
| 37 | UniformMordellCount | UniformMordellCount.Statement (project-08) | pass |
| 38 | UniformMordellCountSharp | UniformMordellCountSharp.Count (project-03) UniformMordellCountSharp.Model (project-08) | pass (a checker reached a limit) |
| 39 | VojtaConjecture | VojtaConjecture.Statement (project-06) | pass (a checker reached a limit) |
| 40 | ZilberPinkConjecture | ZilberPinkConjecture.Statement (project-zilber-pink) | pass |
| 41 | ZilberPinkHeights | ZilberPinkHeights.Statement (project-zilber-pink) | pass | 

The 15 projects 

| Project | Statements (or parts) proved in it | Size | State |
|---|---|---|---|
| project-01 | BombieriLangConjecture, LangSilvermanConjecture, ShafarevichVarieties, SzpiroConjectureSharp, TorsionConjecture | 13,128 modules 1,881,892 lines | all targets pass; some checkers reached a limit on some targets |
| project-02 | AbcInequalityRelative, BogomolovMiyaokaYau, EffectiveFaltings, EffectiveShafarevich, SharpMordellConjecture | 11,457 modules 1,642,299 lines | all targets pass; some checkers reached a limit on some targets |
| project-03 | EffectiveMordell, EffectiveMordellSharp, EffectiveRidout, ErdosSzemeredi, FueterPolyaExplicit, HeightConjecture, SkolemPositivity, SkolemProblem, UniformMordellCountSharp | 8,042 modules 1,145,984 lines | all targets pass; some checkers reached a limit on some targets |
| project-04 | BombieriLangHeights, BombieriLangHypersurface, SerreUniformityQuestion, UniformBombieriLang | 7,805 modules 1,177,318 lines | all targets pass; some checkers reached a limit on some targets |
| project-05 | BombieriLangConjecture, BombieriLangHeights, EffectiveFaltingsCosets, FueterPolyaConjecture, SzpiroConjecture | 7,091 modules 1,044,785 lines | all targets pass; some checkers reached a limit on some targets |
| project-06 | EffectiveMordellSharp, SerreUniformityQuestion, VojtaConjecture | 6,152 modules 798,334 lines | all targets pass; some checkers reached a limit on some targets |
| project-07 | FueterPolyaConjecture, PolynomialValues, SerreUniformityQuestion | 4,786 modules 641,398 lines | every check passes for every target |
| project-08 | SerreUniformityQuestion, UniformMordellCount, UniformMordellCountSharp | 4,666 modules 651,470 lines | all targets pass; some checkers reached a limit on some targets |
| project-09 | BombieriLangHeights | 4,235 modules 638,836 lines | all targets pass; some checkers reached a limit on some targets |
| project-10 | SzpiroConjecture, SzpiroConjectureSharp | 4,076 modules 547,411 lines | every check passes for every target |
| project-11 | AbcInequalityRationals, ClassGroupsAndFields, EffectiveRoth, EffectiveSubspace, MordellPlaneCurves | 3,434 modules 482,641 lines | all targets pass; some checkers reached a limit on some targets |
| project-12 | FourTermEquation | 3,282 modules 623,016 lines | every check passes for every target |
| project-13 | AbcInequalityFields, AbcInequalityRelative | 3,175 modules 499,037 lines | every check passes for every target |
| project-zeros | ArtinHolomorphy, DedekindConjecture, ExtendedRiemannHypothesis | 6,408 modules 918,800 lines | every check passes for every target |
| project-zilber-pink | ZilberPinkConjecture, ZilberPinkHeights | 12,590 modules 1,884,333 lines | every check passes for every target |
