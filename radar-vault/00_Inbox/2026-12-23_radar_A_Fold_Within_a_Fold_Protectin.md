---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32021
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# A Fold Within a Fold: Protecting Sensitive Biomolecular Designs via Protein Steganography

> Nguồn: https://arxiv.org/abs/2612.32021 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32021v1 Announce Type: new 
Abstract: AI-driven protein design increasingly relies on multi-stage workflows in which backbones and sequences pass among generative models, inverse-folding tools, structure predictors, shared infrastructure, and collaborators. These intermediate artifacts encode fold-level design intent and can seed candidate libraries, making them valuable biomolecular assets. Yet exchanging them in explicit backbone or sequence form exposes the underlying asset's identity and design intent. We introduce protein steganography, a protein-native representation layer that packages a structural or sequence payload inside a cover-like backbone. It carries a sensitive, reusable protein design asset through subtle geometric modulation while preserving the carrier's global appearance and the recovered payload's biological utility. We propose ProHider, which parameterizes this channel through an asymmetric retrieve--write--read mechanism. Geo-Fusion retrieves secret token semantics and structural pair relations; AP-Injector uses cover-derived atom features and typed geometric biases to write the fused payload as atom-specific coordinate codes; and modality-specific revealers recover a backbone or sequence from stego geometry. On CAMEO and CASP benchmarks, ProHider reduces average cover--stego RMSD and secret--recovery RMSD by 59.4% and 47.4%, respectively, relative to the strongest baseline. ProteinMPNN--AlphaFold3 refolding and downstream evaluations further show that recovered structures retain fold-level design intent and biological semantics. These results position protein steganography as a new representation primitive for low-visibility exchange in AI-driven protein design workflows.
