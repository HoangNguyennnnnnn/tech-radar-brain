---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14248
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# SCALE: Size-Conditioned Approximation of Data Shapley via Local Expansions

> Nguồn: https://arxiv.org/abs/2612.14248 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14248v1 Announce Type: new 
Abstract: Data Shapley offers a principled framework for data valuation, but direct computation is prohibitive because it requires retraining models on an exponential number of subsets. Existing methods based on coalition sampling or influence approximations often remain computationally expensive or yield inaccurate estimates. In this paper, we propose \textsc{SCALE} (\textbf{S}ize-\textbf{C}onditioned \textbf{A}pproximation of Data Shapley via \textbf{L}ocal \textbf{E}xpansions), which constructs shared reference models at different coalition sizes in a continuous training-weight space and applies first- and second-order local expansions to approximate coalition utilities or marginal contributions. By exploiting the polynomial structure of these approximations and known within-size inclusion probabilities, \textsc{SCALE} obtains analytical Data Shapley estimates without coalition sampling or per-coalition retraining. Across seven classification benchmarks, \textsc{SCALE} reduces RMSE by $2.3\times$--$323\times$ over influence baselines, reaches the reported accuracy targets in less time than the matched sampling baselines, and outperforms both families in label detection and data removal on a noisy CIFAR-10 MLP.
