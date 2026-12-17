---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25716
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# PinPatch: Self-Evolving Agent Procedures that Learn from Failure without Self-Diagnosis

> Nguồn: https://arxiv.org/abs/2612.25716 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25716v1 Announce Type: new 
Abstract: Agents built on small open LLMs fail on long-horizon interactive tasks, and self-evolving agents try to learn from these failures by verbalized self-diagnosis, which small models do poorly. We present PinPatch, in which executable procedures induced from demonstrations do most of the acting and the LLM is consulted only to decide, repair or finish. PinPatch learns from failure without verbalization: probes on the frozen policy's hidden states, supervised only by episode outcomes, block actions that doom an episode, including ones hand-written guards miss, and assign credit for a failure to the procedure steps responsible, and credit-ordered edits are kept only if re-execution confirms them. With Qwen2.5-7B on four AgentGym environments, PinPatch outperforms all prompting baselines with far fewer LLM calls and, without training the policy, a model fine-tuned on 8.6k expert trajectories; the results hold across five model families. Our analysis also supports the premise of learning without self-diagnosis: ordering candidate repairs by the LLM's own diagnosis is no better than random, whereas outcome-supervised credit finds a repair in fewer tries. Code: https://github.com/BaiCubed/PinPatch.
