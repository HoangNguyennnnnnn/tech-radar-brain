---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33959
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Characterizing Human-Agent Dynamics in Agent-authored Pull Requests

> Nguồn: https://arxiv.org/abs/2612.33959 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33959v1 Announce Type: new 
Abstract: Pull requests (PRs) are becoming the primary interface through which coding agents contribute to software repositories, yet how these contributions are reviewed remains poorly understood. Existing evaluations largely reduce agent-authored PRs to a single endpoint (e.g., merged or closed). This collapses fundamentally different review histories into the same label: a PR integrated without any visible feedback looks identical to one that went through several rounds of feedback and revision. We argue that agent-authored PRs must instead be studied as workflows. To this end, we reconstruct four stages, namely Entry, Feedback, Feedback-response Cycles, and Integration, from public GitHub timelines across a same-window corpus of 325,523 agent-authored PRs, linked to comments, reviews, commits, actor metadata, and outcomes. Only 10.5% of agent-authored PRs receive review-relevant feedback under our main filter (26.6% receive any comment or review), and among these, the first such feedback is nearly as likely to come from an agent (47.4%) as from a human (50.0%), so first-line triage is itself partly automated. Most PRs follow one of two low-interaction pathways, no visible feedback (73.4%) or feedback without a code response (13.6%), while cycle-bearing PRs show larger post-feedback revisions. Late-feedback PRs, whose final feedback follows the last code change and is often approval-like, merge most often. Still, this pathway also includes PRs with earlier revision cycles, so approval and merge labels alone do not reveal how much iteration occurred. Merge rate and review presence are therefore incomplete proxies for how agent-authored contributions are handled, and PR-thread workflow signals should be reported alongside acceptance when evaluating coding agents. We publicly share our code and data for future research.
