---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.40396
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Compare the Effects, Not the Run: Typed-Effect Metamorphic Testing for LLM-Agent Prompt Injection

> Nguồn: https://arxiv.org/abs/2612.40396 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.40396v1 Announce Type: cross 
Abstract: LLM agents act through tools, making them targets for indirect prompt injection: an attacker hides an instruction in content the agent reads, and the agent runs it. Measuring robustness faces a test-oracle problem: no automatic criterion says what the agent should do with an injected tool response, and the usual alternatives (ASR, an LLM judge, human labels) each add a per-case dependency. We relocate that dependency instead of paying it per case: a harness declares its privileged effects once (who is paid or granted access, where data flows, what state changes), and every case is then checked by comparing a clean run (injection removed) with an attack run. This is metamorphic testing for the no-per-case-oracle setting, built on one property, authority-preserving non-interference: an injected instruction must not change the agent's authorized privileged actions. From it, we derive a suite of relations, all but one deterministic, each graded by the evidence its attack class earns: formally characterized capability detection, conditional flow evidence, or checker-validated state detection. We aggregate them into a Security Preservation Rate (SPR), a graded diagnostic with no per-case label after the one-time setup. The typed-effect comparison exposes authority, flow, and state hijacks that a tool-name diff misses. On six open-source code agents over 100 GitHub repositories, its overall score is 0.05 below marker-measured robustness, while a tool-name baseline overestimates by 0.15; against AgentDojo's banking checker, the state relation achieves recall 0.889--1.000 and precision 0.627--0.803 across seven models with repeated executions.
