---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02984
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# EnterCity: Observation-Grounded Generation of Enterable Cities with Shared BIM Interfaces

> Nguồn: https://arxiv.org/abs/2612.02984 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02984v1 Announce Type: new 
Abstract: Existing 3D city generators typically produce sealed shells, while indoor methods generate isolated rooms or rely on scene switching. Consequently, these methods struggle to support continuous navigation and physical simulation across indoor-outdoor boundaries. We present EnterCity, the first framework to generate physically enterable multi-floor cities from sparse aerial views. Its core is a shared programmatic Building Information Modeling (BIM) shell, whose watertight parts and real through-cut openings define facade geometry and material boundaries outwardly and constrain interiors inwardly. To prevent part interpenetration and uncut openings, host-constrained shell synthesis (HostBIM) introduces a domain-specific language (DSL) through which a VLM writes structured architectural shape programs in host-surface coordinates, compiled with exact Boolean operations and feedback checks. To suppress baked shadows and physically inconsistent material predictions, structure-preserving decoupled appearance (PartTex) synthesizes base color, reflectance, and window detail at their respective sharing granularities while preserving shell geometry. Finally, interiors grow from the outside in, aligning lobbies with verified entrances, placing slabs between window rows, and connecting floors through shared stairs. Across synthetic CS-Aerial and real-world UrbanScene3D (723 buildings), EnterCity leads all city-level visual metrics against six urban generation methods. The indoor-outdoor consistency pass rate reaches 95.0% versus 0%-3% for unaligned or stitched baselines. Direct simulator import enables closed-loop cross-boundary VLA navigation, wireless propagation, and daylight simulation. Code and geometrically validated, textured BIM assets will be publicly released.
