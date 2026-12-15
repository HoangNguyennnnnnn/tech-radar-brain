---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17707
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# DIET-PATE: PATE without Public In-Distribution Data for Centralized and Distributed Private Learning

> Nguồn: https://arxiv.org/abs/2612.17707 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17707v1 Announce Type: new 
Abstract: PATE (Private Aggregation of Teacher Ensembles) is a canonical framework for differentially private learning, but it depends on unlabeled public data from the same distribution as the private training data. This requirement is often unrealistic in sensitive domains and limits the applicability of PATE in distributed collaborative learning. To solve the problem, we introduce the DIET-PATE framework that removes this assumption on public in-distribution data. Therefore, it jointly leverages (1) programmatically generated synthetic data to pretrain teachers and student without consuming privacy budget, and (2) data-free knowledge distillation to mitigate the covariate shift when transferring knowledge using out-of-distribution synthetic queries. Furthermore, we show that our approach seamlessly extends to CaPC (Confidential and Private Collaborative) learning, where only PATE can be used to provide privacy guarantees since teacher models are trained by different entities and exchange knowledge only via labels. Therefore, we propose DIET-CaPC, which replaces CaPC's encrypted private queries with non-private synthetic queries and trains a single shared student model from privately aggregated labels. This removes the main computational bottleneck of private inference in CaPC while preserving PATE-style differential privacy guarantees. Together, DIET-PATE and DIET-CaPC make PATE-based private learning practical without public in-distribution data.
