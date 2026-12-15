---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17986
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# RetroGraft: Verifier-Guided Multi-Scale Repair for LLM-Based Retrosynthesis Planning

> Nguồn: https://arxiv.org/abs/2612.17986 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17986v1 Announce Type: new 
Abstract: Multistep retrosynthesis planning aims to identify feasible synthesis routes from target molecules to commercially available starting materials. Despite recent progress in planning with large language models (LLMs), direct route generation with general-purpose LLMs remains challenging because limited chemical grounding can yield impractical reactions or unresolved non-stock leaves. Executable verification separates reaction failures from stock-completion failures: repairing an ungrounded reaction can change downstream intermediates, whereas each non-stock leaf in a reaction-grounded route defines a localized completion target. RetroGraft operationalizes this distinction as a budgeted, verifier-gated multi-scale repair policy over one current route. The policy first uses verifier feedback for bounded complete-route revision, allowing reactions and intermediates to change jointly. At budget expiry, routes with reaction failures stop; otherwise, RetroGraft recursively completes non-stock leaves, grafts only verified subroutes, and rechecks the full route. Across four benchmarks, a single RetroGraft attempt is competitive with the strongest included single-attempt planners, while bounded test-time scaling achieves state-of-the-art success rates of 94.2% on Hard190 and 99.0% on Pistachio-hard. Beyond success rate, complementary evaluations favor RetroGraft routes over those from the evaluated LLM planners. On matched targets, ChemCensor assigns higher scores to RetroGraft than to two LLM-planner baselines, and in a blinded three-way comparison among RetroGraft, literature, and Retro* routes, an LLM judge prefers RetroGraft in 57.4% of decisive cases.
