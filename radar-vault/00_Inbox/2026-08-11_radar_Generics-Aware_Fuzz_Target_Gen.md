---
type: rss-capture
created: 2026-08-11
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2608.08637
published: "Tue, 11 Aug 2026 00:00:00 -0400"
---

# Generics-Aware Fuzz Target Generation for Rust Libraries via Structured API Analysis

> Nguồn: https://arxiv.org/abs/2608.08637 · 📅 Tue, 11 Aug 2026 00:00:00 -0400

arXiv:2608.08637v1 Announce Type: new 
Abstract: Fuzzing Rust library APIs requires constructing well-typed, compilable call sequences that satisfy ownership rules, generic parameters, and trait bounds; existing tools ignore these constraints or use shallow heuristics, yielding low coverage. We present GRAFT, which extracts structured API information from Rust documentation, builds an API dependency graph via recursive generics-aware type matching, and uses topology-guided traversal plus LLM synthesis with compiler-error feedback to produce compilable fuzz targets. On 13 crates from crates.io, GRAFT achieves 80.75% macro-average API coverage at 96.19% compilation success, outperforming RULF and RPG by 4.76x and 2.43x, and reaching 1.41x the average API coverage of deepSURF on crates with unsafe-reaching APIs.
