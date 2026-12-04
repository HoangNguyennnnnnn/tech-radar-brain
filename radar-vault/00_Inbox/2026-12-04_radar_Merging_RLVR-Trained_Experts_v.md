---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03299
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Merging RLVR-Trained Experts via Policy-Shift-Guided Spectral Alignment

> Nguồn: https://arxiv.org/abs/2612.03299 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03299v1 Announce Type: new 
Abstract: We propose Policy-Shift-Guided Spectral Alignment (PSA), a novel model-merging framework for experts independently post-trained using reinforcement learning with verifiable rewards (RLVR). It consolidates these experts into a single model without joint retraining. We first show that existing merging methods fail to preserve RLVR-acquired behaviors by attenuating expert-base log-probability shifts at token positions where an expert diverges from the base model. To address this limitation, PSA formulates a low-rank projection objective that preserves layer outputs along rollout trajectories, identifying expert subspaces active at reasoning-pivotal tokens. Specifically, it constructs a policy-shift-weighted Gram matrix using token-level log-probability differences and uses this matrix to guide the low-rank truncation of each expert update. PSA also polar-orthogonalizes the truncated bases across experts to reduce cross-expert conflict and rescales each retained update to the Frobenius norm of its original task vector before aggregation. Across five Qwen2.5-7B and three Qwen3-1.7B RLVR experts, PSA outperforms existing merging techniques in macro-averaged performance across benchmarks, while retaining expert-induced token-level policy shifts.
