---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23566
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# TradingTeam: Programmatic Multi-Agent Orchestration for Financial Decision Making

> Nguồn: https://arxiv.org/abs/2612.23566 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23566v1 Announce Type: new 
Abstract: Autonomous financial trading aims to make market-informed decisions that generate returns, imposing two competing requirements on large language model (LLM)-based agents: adapting to the external market dynamism of each trading day while preserving internal logic fidelity in how specialist analyses are combined. Existing methods either rely on predefined workflows, which limits their adaptability to dynamic market conditions, or employ flexible multi-agent frameworks that lack explicit financial collaboration logic. In this paper, inspired by how human financial teams reach daily decisions, we propose TradingTeam, a multi-agent trading system that jointly addresses external market dynamism and internal logic fidelity through dynamic multi-agent instantiation and programmatic orchestration over a financial intermediate representation (IR). Specifically, at each decision point, a meta agent first instantiates a team of specialists tailored to the current market state from a shared agent pool. An orchestration agent then generates an executable program in the financial IR, whose nodes interleave agent invocations with deterministic operator primitives that encode explicit financial aggregation logic. To keep pace with evolving market conditions, we further introduce a reflection agent that continually updates both the agent pool and the IR primitives based on prior decisions and subsequent market movements. In this way, TradingTeam enables a multi-agent system to emulate how a human financial team dynamically organizes specialists and coordinates their analyses to reach daily trading decisions. Experiments on five widely used trading benchmarks demonstrate that TradingTeam outperforms existing multi-agent trading systems, highlighting its potential for autonomous financial trading.
