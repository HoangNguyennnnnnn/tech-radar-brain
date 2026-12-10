---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13786
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# SkewGuard: Lineage-Guided Localization of Silent Feature Inconsistencies in Forecasting Pipelines

> Nguồn: https://arxiv.org/abs/2612.13786 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13786v1 Announce Type: new 
Abstract: An incorrect feature transformation can leave a forecasting service running while its error propagates through correct operators. SkewGuard ranks operators by the overlap between their declared dependencies and discrepant final feature columns. It then checks candidates against a trusted reference on their actual serving inputs. Unlogged values require replay of deployed code on its original snapshot and state; a check remains unverified when that evidence is unavailable. On one electricity-demand series, we test 150 controlled scenarios and assess forecasting effects with two fixed predictors; validation and testing share the graph and mutations. Four allowed checks verify all 120 single-fault roots, compared with 100 for both residual-ranked verification and lineage-topological scanning. At budget ten, mean total executions are 13.33 for SkewGuard, 15.29 for residual-ranked verification, and 11.00 for first-divergence verification with full logging. No two-fault case is completely localized within four checks. The ordering reduces work for the tested single faults under sparse logging, but offers no low-budget advantage for complete diagnosis of the tested fault pairs.
