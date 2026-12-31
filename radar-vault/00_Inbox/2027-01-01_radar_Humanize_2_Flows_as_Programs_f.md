---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.47497
published: "Thu, 31 Dec 2026 00:00:00 -0500"
---

# Humanize 2: Flows as Programs for Large-Scale Agentic Work

> Nguồn: https://arxiv.org/abs/2612.47497 · 📅 Thu, 31 Dec 2026 00:00:00 -0500

arXiv:2612.47497v1 Announce Type: new 
Abstract: As coding agents write and verify code, programmers shift from coding implementations line by line to programming the outer flow that coordinates agents, sessions, and environments. Markdown harnesses provide only soft control within one session, while ad-hoc scripts weld workflows to specific models and CLIs. We present Humanize 2 (hmz), a Python-embedded language and runtime bringing hard control to large-scale agentic work. hmz unifies deterministic Python procedures with unmodified coding-agent CLIs in one call graph: flows independently control sessions, workspaces, parallelism, nested budgets, and recovery, while agents invoke host functions and sub-flows via reflective tools. Decoupling flow logic from launch bindings across 14 CLIs shrinks Humanize's original Ralph Loop with Agent Review (RLAR) from 118 files to 7 and enables controlled flow science. We document long-horizon deceleration and harness staleness. Context resets, vendor diversity, gated parallelism, and dynamic task graphs consistently help. hmz flows achieve a 78.2% any-medal rate on MLE-bench, 864 cycles on Anthropic's performance take-home ($1.72\times$ faster than the interview bar), and $4.42\times$ the throughput of stock SGLang. Quantization Design Agents (QDA) exceed the accuracy of the best public recipe on 11 of 12 model-precision pairs for 19-75 USD in agent tokens per search. Our flows solve 291 of 322 problems on Lean-Eval, produce Lean proofs for all eight tested OpenAI research problems (up to 165 concurrent agents), and generate 27 bug reports across 11 open-source projects.
