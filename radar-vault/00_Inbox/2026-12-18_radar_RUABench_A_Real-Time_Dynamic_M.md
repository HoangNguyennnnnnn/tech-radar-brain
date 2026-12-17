---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25287
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# RUABench: A Real-Time Dynamic Manipulation Benchmark for Robot-Use Agents

> Nguồn: https://arxiv.org/abs/2612.25287 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25287v1 Announce Type: new 
Abstract: Robot-use agents powered by foundation models have emerged as a promising paradigm for general-purpose robotic manipulation, bringing strong reasoning and planning capabilities to physical tasks. However, their substantial inference latency threatens reliable deployment in dynamic environments where scenes evolve continuously under finite temporal windows. Existing manipulation benchmarks either freeze simulation during inference or approximate latency without capturing continuous closed-loop interaction, obscuring how decision delays govern execution. To bridge this gap, we introduce the Robot-Use Agent Benchmark (RUABench), comprising 73 dynamic task configurations across household, logistics, and laboratory scenarios, four robot embodiments pairing single or dual arms with grippers or dexterous hands, and five core manipulation capabilities. Across four progressive timing modes from offline execution to real-time pacing, RUABench binds physical simulation time to wall-clock inference latency so that action timing becomes a direct criterion for task success. To sustain accurate real-time simulation, we introduce systematic runtime optimizations with strict timing monitoring and a unified non-blocking interface. Evaluating representative robot-use agents and end-to-end policies reveals steep real-time degradation and complementary trade-offs between generalization and responsiveness across paradigms. Our diagnostic analysis further shows that while deeper reasoning brings substantial gains under relaxed timing, its advantage over low-effort reasoning narrows sharply under real-time deadlines, as synchronous turn-based execution leaves most online time blocked on inference. The project page is available at https://ruabench.github.io/ .
