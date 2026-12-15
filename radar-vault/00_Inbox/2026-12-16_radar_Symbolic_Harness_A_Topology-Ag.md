---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19545
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# Symbolic Harness: A Topology-Agnostic Derive-and-Reason Framework for Analog Design

> Nguồn: https://arxiv.org/abs/2612.19545 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19545v1 Announce Type: new 
Abstract: Analog circuit design is a reasoning-intensive process that requires designers to analyze circuit behavior. Large language models (LLMs) have advanced analog design automation, but existing methods face a fundamental trade-off: simulation-driven approaches can be applied across topologies but lack analytical reasoning, whereas knowledge-retrieval approaches support analytical reasoning but rely on manually constructed rules or previously documented knowledge. A general reasoning framework must instead derive analytical knowledge directly from the circuit. This paper presents Symbolic Harness, a topology-agnostic framework for analog design reasoning. It uses a symbolic engine to derive analytical equations from netlists and compiles them into a reasoning-oriented intermediate representation (IR) that explicitly exposes behavioral roles and controllable parameter dependencies. LLMs reason over this structured IR to generate verifiable design actions. Across eight LLMs and 30 operational amplifier topologies, Symbolic Harness achieves a 92.5% design success rate under deterministic validation, versus 50.4% with numerical feedback, and 65.4% with retrieval. Beyond pass rate, it yields higher-quality designs and explanations that better match verified circuit behavior, with repeated runs confirming strong robustness across diverse LLMs.
