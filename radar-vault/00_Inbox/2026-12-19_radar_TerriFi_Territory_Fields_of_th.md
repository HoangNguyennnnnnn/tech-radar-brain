---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27792
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# TerriFi: Territory Fields of the Earth

> Nguồn: https://arxiv.org/abs/2612.27792 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27792v1 Announce Type: new 
Abstract: Location encoders map geographic coordinates to representations summarizing local semantic information. However, most use a single network to represent a huge, constantly changing Earth. Fitting this into one model is difficult, and updating it as new data arrives is costly. Moreover, these models represent the Earth through scale-ambiguous points, whereas people understand geography through various regions, from cities to biomes. Building on this intuition, we propose TerriFi, which partitions the Earth into semantically coherent territories that can be fitted and updated independently, mirroring how geospatial data is natively stored. Each territory is represented by a compact local code that a shared decoder maps to a full embedding. This structure enables efficient, localized updates, as fitting to new imagery only requires updating the territories the new data covers, while additional modalities can be incorporated as independent layers. TerriFi also natively represents the Earth as a collection of regions instead of scale-ambiguous points, giving a native way to answer region and polygon queries: any area is a composition of the lightweight territories it overlaps with no expensive point sampling. Despite being one-third the size of the strongest published location encoder, TerriFi outperforms it on point and regional benchmarks. Compared with an implicit encoder trained on the same data, TerriFi is more accurate and faster, while supporting local updates and additional modalities without degrading performance.
