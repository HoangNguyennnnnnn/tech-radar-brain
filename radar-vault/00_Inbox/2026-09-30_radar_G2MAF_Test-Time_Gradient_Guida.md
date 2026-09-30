---
type: rss-capture
created: 2026-09-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2609.31286
published: "Tue, 29 Sep 2026 00:00:00 -0400"
---

# G2MAF: Test-Time Gradient Guidance for Multi-Agent Flow Policies

> Nguồn: https://arxiv.org/abs/2609.31286 · 📅 Tue, 29 Sep 2026 00:00:00 -0400

arXiv:2609.31286v1 Announce Type: new 
Abstract: Offline multi-agent reinforcement learning (MARL) learns cooperative policies from fixed datasets without further environment interaction and a learned policy is frozen at deployment. Such a frozen policy typically proposes a single joint action and executes it directly at deployment time. However, this one-shot deployment often commits to a suboptimal proposal, even when better nearby alternatives remain consistent with the behavior data. To address this issue, we propose Gradient Guided Multi Agent Flow (G2MAF), a refinement framework for optimizing joint policies at test-time. G2MAF applies one globally normalized, projected critic gradient to guide and coordinate all agents' corrections while keeping the action both feasible and close to the frozen policy proposal. Across 24 MPE and SMAC settings, its canonical variant improves 20 frozen settings, with mean relative gains of 9.2% on MPE and 8.9% on SMAC, with model inference latency increased by about 6% only.
