---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.34761
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# RAVEN: Repository-Aware Code Review via Context Navigation and Reusable Review Knowledge

> Nguồn: https://arxiv.org/abs/2612.34761 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.34761v1 Announce Type: new 
Abstract: Code review is a crucial practice for ensuring software quality, motivating extensive research on automated code review. Recent advances in code agents have further extended automated code review from analyzing isolated code changes to actively exploring repository-level context. However, existing agentic approaches rely on incremental, tool-based exploration and mainly use model parametric knowledge or predefined review rules. Such exploration driven by locally observed evidence may overlook cross-file evidence required for reliable review, while review knowledge in historical reviews (e.g., repository-specific practices and review patterns) remains underutilized. To address these limitations, we propose RAVEN, a repository-aware and review-knowledge-augmented agentic framework for review comment generation. Specifically, RAVEN first constructs a task-oriented repository navigation to guide subsequent agent exploration. It then transforms historical reviews into reusable review knowledge, enabling agents to leverage repository-specific practices and review patterns. Finally, RAVEN leverages a review harness to integrate repository navigation and review knowledge for evidence-grounded review comment generation. We conduct extensive experiments across three contemporary LLMs, showing that RAVEN consistently outperforms strong baselines in both review issue identification and localization, with average F1 improvements of 44.2% and 39.3%, respectively. Human evaluation further confirms substantially higher comment usefulness, highlighting the value of combining repository navigation with reusable review knowledge for more reliable agentic code review.
