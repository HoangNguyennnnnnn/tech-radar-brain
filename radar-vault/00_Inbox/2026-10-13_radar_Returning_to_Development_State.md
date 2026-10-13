---
type: rss-capture
created: 2026-10-13
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2610.13841
published: "Mon, 12 Oct 2026 00:00:00 -0400"
---

# Returning to Development States: When Full Sandbox Snapshots Help Coding Agents

> Nguồn: https://arxiv.org/abs/2610.13841 · 📅 Mon, 12 Oct 2026 00:00:00 -0400

arXiv:2610.13841v1 Announce Type: cross 
Abstract: Coding agents often make useful progress before they fail, but retry-from-scratch discards the machine state created along the way. This makes failure recovery an interesting search problem: if intermediate environment states preserve meaningful progress, restoring and branching from them could outperform repeatedly restarting from the initial state. We implement Go-Explore-style search over full Daytona snapshots and find that higher and more efficient solve rates depend mainly on progress that sits outside the repository, such as databases, services, and other runtime state. Our results suggest that full-snapshot search is most effective when long-horizon coding work spans multiple services whose state cannot be reconstructed from a single diff.
