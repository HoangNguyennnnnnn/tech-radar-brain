---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02853
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Machine Learning Moment Closure for the Radiative Transfer Equation: Enforcing Hyperbolicity and Wave-Speed Bounds

> Nguồn: https://arxiv.org/abs/2612.02853 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02853v1 Announce Type: new 
Abstract: The accuracy of moment methods for radiative transfer depends on the closure of the radiation pressure tensor. Neural closures can be more accurate than analytical ones. However, neural closures may lose hyperbolicity or produce characteristic speeds that exceed the speed of light. We propose a hyperbolic neural (HN) closure for moment systems that, by construction, guarantees hyperbolicity and bounds the magnitude of every characteristic speed by the speed of light for every fixed value of the gradient features. The network predicts the coefficient matrices of the quasilinear moment system through a common symmetric positive definite symmetrizer. Every directional matrix is therefore diagonalizable with real eigenvalues. We show that the speed-of-light bound in every direction is equivalent to a family of matrix inequalities indexed by the direction. In two spatial dimensions, the matrix Fej'er-Riesz theorem reduces this family to a single linear matrix inequality. A closed-form constraint layer maps every network output into the admissible set. The resulting matrices are used directly in a partially conservative discontinuous Galerkin scheme. We demonstrate the closure on the two-dimensional M1 system for lattice, two-source, and crooked-pipe benchmarks. The characteristic speeds stay below the speed of light at every recorded iteration. A single HN closure predicts the steady energy density more accurately than the Levermore and Minerbo closures in all fifteen material settings, including twelve not used for training.
