---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25155
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# CLI-First Development for AI Agents: An Experience Report Comparing CLI and MCP

> Nguồn: https://arxiv.org/abs/2612.25155 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.25155v3 Announce Type: replace-cross 
Abstract: Teams that let AI agents use their software have to decide how to expose it. They can offer a command-line interface (CLI) that the agent drives from a shell, a Model Context Protocol (MCP) server with typed tools, or both, and they also have to decide what to tell the agent about the interface they pick. Practitioners argue that CLIs are cheaper for agents, but the few measurements disagree. This paper is an industrial experience report from one product, a personal-finance application that I develop alone with coding agents under a CLI-first rule. Under this rule a capability is done only when it works from the CLI, and the CLI is the reference client for the other clients. With the rule only written down, CLI coverage fell behind until a dedicated phase restored it, and an agent working through the CLI found an approval gate that held only on the web path. I then held the product fixed and varied the protocol, what the agent was told about the interface, and whether it could compose operations into a script. The experiment covered six tasks, two models from one provider and one agent harness. In this setting, what the agent was told had a larger effect on cost than the protocol did. Agents that learned the CLI from its help cost 1.6 to 2 times as much as agents given the curated MCP server. With a one-page command sheet, the CLI cost about as much as the server on chains of dependent steps for the stronger model, and composed scripts cost 36-39% less on two tasks that repeat an operation. On the other hand, composition also put many writes behind one tool call whose arguments were not visible before it ran. No person reviewed the runs, so the consequences for oversight are hypotheses. Follow-ups designed after these results, on the product as since rewritten, show the same pattern. All runs, transcripts and analyses are released.
