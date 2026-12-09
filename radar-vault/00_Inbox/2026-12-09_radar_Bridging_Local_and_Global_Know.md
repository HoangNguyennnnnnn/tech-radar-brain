---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13115
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Bridging Local and Global Knowledge Gap: An LLM Augmented Dual-Scale Graph Learning Framework for Joint Information Extraction

> Nguồn: https://arxiv.org/abs/2612.13115 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.13115v1 Announce Type: new 
Abstract: Joint Information Extraction (IE) serves as a pivotal step in automated Knowledge Graph construction. Current joint IE methods focus on constructing dependency graphs with identified entities and triggers to capture cross-instance or cross-task dependencies, thereby facilitating accurate extraction of information. However, existing graph-based prediction models employ fully connected graphs to model interactions, neglecting positional awareness and global semantics, which leads to the loss of fine-grained information and inaccurate dependency modeling. To address these limitations, we propose a novel Dual-Scale Graph Learning framework that enhances instance representations at both fine-grained and coarse-grained levels. At the fine-grained level, we introduce Neural Ordinary Differential Equations to model continuous positional dynamics, generating position-sensitive node representations that inject directionality and distance-awareness into the graph structure. Concurrently, an adaptive distance decay mechanism is designed to dynamically adjust connection strengths between nodes based on relation types, enabling precise modeling of spatial dependencies at various scales. At the coarse-grained level, we construct a global information prompt library using a Large Language Model (LLM) and employ a density-adaptive fusion strategy to dynamically balance local positional information with global semantic knowledge. Extensive experiments on four benchmark datasets demonstrate that our proposed framework outperforms state-of-the-art baselines, validating the effectiveness of our framework.
