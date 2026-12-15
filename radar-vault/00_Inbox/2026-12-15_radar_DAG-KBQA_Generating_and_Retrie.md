---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17493
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# DAG-KBQA: Generating and Retrieving Logical Forms for Knowledge Base Question Answering via Directed Acyclic Graph Topology

> Nguồn: https://arxiv.org/abs/2612.17493 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17493v1 Announce Type: new 
Abstract: Knowledge Base Question Answering (KBQA) increasingly relies on Large Language Models (LLMs) to generate executable logical forms (LFs), yet existing semantic parsing pipelines still treat LFs largely as flat token sequences and retrieve relations through broad global searches. This mismatch weakens complex LF generation and creates large, noisy retrieval spaces. We propose DAG-KBQA, a topology-aware framework that exploits the intrinsic Directed Acyclic Graph (DAG) structure of LFs for both generation and retrieval. DAG-Guided LF Generation decomposes semantic parsing into source node identification and LF structure construction under unified instruction tuning, reducing the burden of generating nested logic in a single sequence. DAG-Based Topological Retrieval then grounds relations by traversing the generated LF topology and restricting each retrieval step to local 1-hop neighborhoods, replacing global combinatorial search with structure-constrained exploration. Experiments on WebQSP and CWQ show that DAG-KBQA achieves state-of-the-art performance in both F1 and Accuracy. Further plug-and-play evaluation shows that the topological retrieval module can be integrated into existing semantic parsing methods and substantially accelerate their retrieval stage.
