---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31645
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# AgentCore RL Toolkit: Scalable and Portable Reinforcement Learning for Long-Horizon LLM Agents

> Nguồn: https://arxiv.org/abs/2612.31645 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31645v1 Announce Type: new 
Abstract: Long-horizon large language model (LLM) agents need environments that preserve state during long I/O waits and provide strong isolation to prevent their actions from affecting other workloads. Amazon Bedrock AgentCore Runtime meets these needs through isolated, serverless microVM sessions, while scaling CPU to zero during I/O-only waits and reclaiming idle memory. To enable model customization for agents running on this execution foundation, we present AgentCore RL Toolkit (ART), an open-source toolkit for scalable and portable agentic reinforcement learning (RL). ART's server and rollout SDK coordinate long-running agent executions, while a shared rollout gateway captures token-level training trajectories and connects the same agent to different training frameworks and APIs. Users can therefore train existing agents on their chosen infrastructure while retaining their prompts, tools, and control flow. Across six industry and research applications, including code migration, automotive assistance, and biomedical evidence retrieval, RL training with ART yields relative performance gains of 11.6% to 78.8%.
