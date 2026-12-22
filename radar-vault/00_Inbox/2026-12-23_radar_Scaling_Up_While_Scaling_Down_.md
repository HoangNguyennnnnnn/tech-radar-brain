---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31619
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Scaling Up While Scaling Down: Enabling Coordination for Teams of Smaller Open-Weight Agents

> Nguồn: https://arxiv.org/abs/2612.31619 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31619v1 Announce Type: new 
Abstract: Increasing the number of agents in a multi-agent team is a promising new axis for scaling, but most prior attempts have scaled only proprietary models, making teams costly to run and hard to analyze due to hidden reasoning. We instead ask how we can scale teams of smaller open-weight agents, and what kinds of problems can be tackled by such teams. To study these questions, we build OPENTEAM, a harness for decentralized agent teams that works across model sizes and families. It first introduces two dimensions to scaling, running agents in parallel and sequentially replacing those that quit with fresh agents. It also manages each agent's context, and lets agents coordinate through messages and artifacts left in the shared repository. These three contributions are critical: we evaluate on 8 tasks across 6 domains, finding that baseline harnesses stagnate while OPENTEAM improves on 6 tasks as we scale up the number of Qwen3.8-27B agents. On ProgramBench pandoc tasks, teams of 8 agents surpass Claude Opus 5.5 on its own, and a team of 128 agents passes 53% of pandoc's hidden tests, compared with 35% for a single Claude Opus 5.5 in the Claude Code harness. Moreover, OPENTEAM works for more capable models such as DeepSeek-V4.1-Flash. By analyzing agent logs, we find that small agents can organize themselves, setting their own coordination rules and taking on specialized roles.
