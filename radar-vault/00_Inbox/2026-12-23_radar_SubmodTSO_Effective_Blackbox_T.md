---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33797
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# SubmodTSO: Effective Blackbox Test Suite Optimization using Submodular Objectives

> Nguồn: https://arxiv.org/abs/2612.33797 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33797v1 Announce Type: new 
Abstract: Regression test optimization approaches such as test suite minimization, test case selection and test case prioritization aim to reduce testing cost by selecting or prioritizing test cases that maximize fault detection rather than executing the entire test suite under limited testing budgets. However, most existing techniques trade effectiveness for computational efficiency, or vice versa, by relying on heuristic optimization methods that lack theoretical guarantees and produce stochastic solutions, making their results difficult to reproduce consistently. We introduce SubmodTSO, a unified framework that formulates diversity-based regression test optimization as monotone submodular function maximization. To the best of our knowledge, this is the first work to model both test suite minimization and test case prioritization within the submodular optimization framework. SubmodTSO defines a family of diversity-enforcing submodular objective functions that can be efficiently optimized using an accelerated greedy algorithm, enabling scalable test selection and prioritization while providing theoretical approximation guarantees for test suite minimization. The framework operates entirely in the black-box setting, requiring only test artifacts as input without access to source code. We evaluate SubmodTSO with multiple submodular functions (facility location, log-determinant, and graph-cut) on the Defects4J v2.0 benchmark for both test suite minimization and test case prioritization, comparing against state-of-the-art black-box baselines. Experimental results demonstrate that SubmodTSO provides a unified solution to both problems and consistently achieves a superior trade-off between fault-detection effectiveness and computational efficiency, outperforming existing methods while providing a principled optimization framework with provable guarantees.
