---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23542
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# NLS: Native Local Search for Asymmetric Routing via Learned Guidance

> Nguồn: https://arxiv.org/abs/2612.23542 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23542v1 Announce Type: new 
Abstract: Many real-world routing settings are inherently asymmetric because travel cost depends on direction. However, high-quality local search solvers, most notably the Lin-Kernighan-Helsgaun (LKH) family, typically handle asymmetry through the Jonker-Volgenant transformation, which expands an $n$-node asymmetric instance into a $2n$-node symmetric one. The absence of a native asymmetric search framework has consequently limited most learning-guided local search research to symmetric Euclidean routing problems. We close this gap on the solver side by developing a native local search for constrained asymmetric routing that operates directly on the original $n$-node directed representation. Beyond the solver itself, we introduce a learning framework tailored to the information consumed by local search. First, row-column cross-entropy trains the model to rank expert tour edges highly among incoming and outgoing candidates, aligning the learning objective with the decisions made during the search. Second, a constraint-informative supervision pretest supports training set filtering by identifying candidate training sets whose expert tours provide meaningful supervision for learning constraint-aware guidance. To our knowledge, our method is among the first to integrate learned incoming and outgoing edge rankings into native $n$-node local search for constrained asymmetric routing. Across synthetic benchmarks and real-world instances, our learning-guided local search achieves consistent improvements over LKH's $\alpha$-nearness candidate guidance on asymmetric routing problems.
