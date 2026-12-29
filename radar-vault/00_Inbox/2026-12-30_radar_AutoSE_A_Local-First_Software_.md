---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.41927
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# AutoSE: A Local-First Software Engineering Agent for Small Open-Weight Models

> Nguồn: https://arxiv.org/abs/2612.41927 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.41927v1 Announce Type: new 
Abstract: LLM-based coding agents can now resolve real repository issues, but they are designed around large hosted models. Developers who cannot share proprietary code, or cannot afford frontier inference, must instead rely on small open-weight models on their own hardware. This setting violates assumptions that current agents make: local runtimes often serve a far smaller context window than the model supports and silently discard the oldest messages, small models emit malformed tool calls, and a model's claim that a task is complete is frequently wrong. We present AutoSE, an open-source tool that developers install with one command and run, through a web dashboard or a terminal, against the models on their own machine. The tool discovers local runtimes by itself, budgets against the context window that the runtime actually serves, routes each request to a workflow whose depth matches the task, accepts completion only when a requirements ledger parsed outside the model confirms it, and keeps every side effect reviewable and reversible. In a benchmark study on 42 recent SWE-rebench tasks with two local models, AutoSE resolved as many tasks as mini-swe-agent and OpenHands. On 20 long-horizon DeepSWE tasks with a larger 27B model, AutoSE passed 29% of the target tests and the other agents at most 1.9%, though none resolved a task. Further, a user study with 21 developers running AutoSE with local models on their own computers showed promising results in perceived usefulness and ease of use.
