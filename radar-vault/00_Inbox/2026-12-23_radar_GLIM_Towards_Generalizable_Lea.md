---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31906
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# GLIM: Towards Generalizable Learning Representation for MILP

> Nguồn: https://arxiv.org/abs/2612.31906 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31906v1 Announce Type: new 
Abstract: Mixed-Integer Linear Programs (MILPs) underpin a wide range of combinatorial optimization applications, and there has been many works in the field of MILPs based on machine learning. However, existing learning-based approaches often struggle to generalize beyond narrow training distributions or specific tasks. In this paper, we introduce GLIM (Generalizable Learning Representation for MILPs), a general-purpose embedding model designed to unify learning across diverse MILP classes and downstream tasks. GLIM is trained on a large corpus of roughly 78,000 instances spanning 2,000 problem classes. Motivated by the observation that problem type and problem scale are orthogonal factors whose interaction drives empirical difficulty, GLIM learns a joint representation that disentangles type, scale, and solving complexity. Each instance is encoded as a bipartite graph and processed by a hybrid architecture that couples GNN modules with Perceiver-like blocks. We evaluate GLIM on two representative MILP tasks to probe representation quality: (i) MILP Instance Retrieval and (ii) MILP Solver Hyperparameter Prediction. Across in-distribution and distribution-shifted settings, including real-world MIPLIB benchmarks, GLIM outperforms strong baselines in most cases and exhibits robust transfer to new classes and sizes. These results indicate that a single, disentangled embedding can serve as a reusable backbone for MILP tasks, enabling broader generalization than task- or class-specific learned components.
