---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25352
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Frames: The Prompt Cache as a Third Category of Agent Context, Beside Memory and Skills

> Nguồn: https://arxiv.org/abs/2612.25352 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25352v1 Announce Type: new 
Abstract: Language agents manage two categories of context: Memory holds what the agent knows (Park et al., 2023; Packer et al., 2023), and Skills hold how it works (Wang et al., 2023; Anthropic, 2025). Both decide what enters the prompt, but neither governs what the prompt costs. For long-running agents, input cost is dominated by the provider's prompt cache. Across 206,753 model calls and 14,022 sessions recorded in a single developer's production workspace on an agent harness for coding and productivity work between July and November 2026, 89.9% of prompt tokens were served from cache. Cache writes were only 9.3% of prompt tokens, yet they accounted for 54-68% of input spend. A hit-rate dashboard reports such an agent as healthy while most of its input budget goes to rewrites.
We propose Frames as a third category of agent context. A Frame is a named, versioned, byte-stable prompt prefix paired with a sharing and lifetime policy, a per-call cost and reset ledger, and a replay evaluation that prices policy changes on recorded traffic before deployment. Like a skill, a Frame is a declarative file (FRAME.md) owned and versioned by the user.
