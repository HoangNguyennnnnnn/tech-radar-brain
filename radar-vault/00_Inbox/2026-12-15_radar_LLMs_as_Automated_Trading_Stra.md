---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.17405
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# LLMs as Automated Trading Strategy Generators

> Nguồn: https://arxiv.org/abs/2612.17405 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.17405v1 Announce Type: new 
Abstract: Many domains require transforming large datasets into solutions that are both executable and explainable, despite large design spaces and limited model context. Pure LLM prompting is often brittle, opaque and non-deterministic. We propose an agentic framework for synthesizing inspectable executable artifacts. The framework grounds reasoning using external context and summary statistics extracted from historical data by LLM-generated code, delegates numerical computation to code-execution tools, produces paired solution representations, a human-readable specification and corresponding machine-executable code, and explores the solution space through an iterative reflect--debug--retest loop.
We instantiate this framework in ATSG (Algorithmic Trading Strategy Generator). Given an asset ticker, ATSG produces a natural-language strategy, corresponding Python code, and a reproducible backtest report. The LLM is used during strategy design/code generation, but not during trading-time execution. Auditability is enhanced by exposing the rules, implementation, and execution results for inspection.
We evaluate ATSG on 19 assets spanning equities, commodities, and cryptocurrency. For each asset, ATSG generates 5 candidates. In full-window backtests, the candidate set attains the strongest trade-level Sharpe statistic for 14/19 assets and the least severe normalized drawdown for 14/19 assets relative to Momentum and simple-moving-average baselines. Under a strict chronological out-of-sample split, at least one frozen ATSG candidate attains the strongest trade-level Sharpe statistic for 12/19 assets. Independent LLM judges assign an average clarity-and-consistency score of 3.53/5. These results demonstrate the feasibility of using LLMs to synthesize traceable and reproducible strategy artifacts under simplified backtesting assumptions.
