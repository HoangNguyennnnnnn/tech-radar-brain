---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14623
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# DexCoRe: Hand-Only Dexterous Retargeting from Offline Hand--Object Interactions

> Nguồn: https://arxiv.org/abs/2612.14623 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14623v1 Announce Type: new 
Abstract: Dexterous-hand teleoperation must bridge morphological differences between human and robot hands, which generally lack a canonical correspondence. Hand-only retargeters are practical to deploy but do not reliably preserve interaction geometry, whereas object-aware methods anchor contacts at the cost of runtime object perception. In precision grasping, we hypothesize that supervising a hand-only retargeter with offline contact-consistent pairs improves unseen-object interaction fidelity over existing baselines, narrows the gap to object-aware methods, and supports live teleoperation. We present DexCoRe, which generates these pairs offline from simulated glove-driven grasps via interaction graphs with contact memory, and runs a structured hand-only predictor with constrained kinematic decoding at 0.99ms on CPU. In preliminary unseen-object evaluation, DexCoRe outperforms DexPilot and GeoRT on most posture, contact, and control metrics while approaching an object-aware reference. Across three real-world tasks (cap unscrewing, nested-cup separation, and in-hand pen regrasp), it raises mean success from 50.0% for DexPilot and 48.3% for GeoRT to 88.3% with shorter timeout-capped completion times.
