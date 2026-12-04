---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03631
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Flow Matching-Based Surrogate Model for Solar-Perturbed Lunar Flyby Tours

> Nguồn: https://arxiv.org/abs/2612.03631 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03631v1 Announce Type: new 
Abstract: As commercial lunar deliveries increase opportunities for missions to the Moon, expectations are growing for low-cost missions that exploit solar-perturbed lunar flybys. A tour of such flybys chains Moon-to-Moon legs, and a tour search evaluates many candidate legs at every flyby, each requiring a costly trajectory optimization under multibody dynamics. Conventional neural networks avoid this cost but return one answer per query, whereas a leg's boundary conditions admit several solution families. This paper proposes a generative surrogate in the planar Sun-Earth circular restricted three-body problem. Given boundary conditions, a conditional flow matching model samples legs of several families as collocation vectors. Within a root-mean-square distance of 10,000 km, 256 samples as generated recall on average 97.5% of the legs optimized at an unseen test condition, and 256 legs retrieved from the nearest training conditions recall 13.1%. The samples are screened by their constraint residual without propagation, and a beam search corrects only the leading candidates and chains them into tours. For three benchmarks modeled on past and planned missions, the beam search builds tours in seconds on one graphics processor after offline training, finding better tours than with retrieved legs in 71 to 84% of the test cases.
