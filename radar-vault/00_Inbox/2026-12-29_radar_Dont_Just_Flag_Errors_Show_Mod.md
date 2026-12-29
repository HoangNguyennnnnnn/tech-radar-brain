---
type: rss-capture
created: 2026-12-29
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.39241
published: "2026-12-28T00:00:00.000Z"
signal: hf 16
---

# Don't Just Flag Errors, Show Models a Way Forward - SteerGen: Steering LLM agents with data-temporal policies

> Nguồn: https://arxiv.org/abs/2612.39241 · 📅 2026-12-28T00:00:00.000Z

👍 16 (Hugging Face Daily Papers) · code: https://github.com/uiuc-focal-lab/steergen — Large language model (LLM) agents increasingly perform tasks such as resolving customer support requests and making bookings. These tasks require agents to follow domain-specific policies across multiple tool calls. Existing guardrails can miss the future consequences of proposed actions, and many offer little guidance after a rejection. This leaves the model with little context for correcting its mistake, often leading to task abandonment or repeated errors. We aim to steer the model away from these failures through corrective feedback. To this end, we design a declarative policy language, write-once temporal data logic (WO-TDL), for expressing rules about the order of actions and relationships between their data values. Our design builds on the observation that important facts, such as an authenticated user identity or an order price, often remain fixed throughout a transaction. We prove that, for every WO-TDL policy, we can decide whether a proposed action preserves the possibility of a policy-compliant completion. We precompute these checks to make online monitoring efficient. When an action is rejected, our algorithms generate actionable feedback, including alternative arguments, short sequences of prerequisite actions, and explanations of when a desired action is impossible. We also extend our approach to adversarial tool responses, deciding whether the agent can guarantee a compliant ending regardless of which tool responses the environment chooses. We implement these techniques in SteerGen and evaluate it on τ^2-bench and MANTRA using frontier GPT models and an open-weight model. SteerGen improves task-completion accuracy over the strongest baseline by up to 18.4 percentage points.
