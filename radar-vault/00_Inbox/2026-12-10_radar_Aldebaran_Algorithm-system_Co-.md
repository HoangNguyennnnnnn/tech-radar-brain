---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13965
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Aldebaran: Algorithm-system Co-design via Micro-cluster Balancing and Adaptive Query Searching for Retrieval-Augmented Generation

> Nguồn: https://arxiv.org/abs/2612.13965 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13965v1 Announce Type: new 
Abstract: The proliferation of Retrieval-Augmented Generation (RAG) systems has driven distributed vector datastores to unprecedented scales, where retrieval latency and throughput become critical bottlenecks. Prior work has shown that partitioning datastores and routing queries to relevant shards can reduce retrieval overheads, but leaves significant performance on the table due to load imbalance across partitions and fixed search parameters that waste compute on easy queries.
To further improve retrieval efficiency and system throughput, we present Aldebaran, an algorithm-system co-design framework that addresses these bottlenecks through two key contributions. First, we introduce a micro-cluster balancing approach, which decouples semantic grouping from physical sharding to create equal-capacity partitions, eliminating the straggler effect that forces GPU idle time at synchronization barriers. Second, we propose an adaptive per-query nprobe selection technique via a lightweight ML model that tailors search depth to query difficulty, reducing unnecessary computation without sacrificing retrieval quality. Across diverse datastore configurations and LLM architectures, Aldebaran reduces end-to-end retrieval latency by up to 1.61x over the strongest distributed baseline and over 8x over monolithic systems, while improving recall on difficult queries from 77.5% to 91%.
