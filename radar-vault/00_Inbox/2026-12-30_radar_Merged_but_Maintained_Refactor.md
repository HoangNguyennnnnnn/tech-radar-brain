---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.42292
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Merged, but Maintained? Refactoring and Code Quality in Agent-Authored Pull Requests

> Nguồn: https://arxiv.org/abs/2612.42292 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.42292v1 Announce Type: new 
Abstract: Autonomous coding agents can now submit pull requests to open-source repositories, raising questions about the quality of the code they produce. In this work, we collect approximately 5 million GitHub pull requests authored by coding agents and humans and study refactoring behavior and maintainability-related signals. Our dataset covers ten agents, four programming languages, and repositories with varying popularity and domains. From this dataset, we analyze a stratified sample of 321,986 merged PRs from humans and six high-activity agents using refactoring detectors, code-smell tools, static maintainability metrics, and two months of post-merge file evolution. We find that agents typically refactor less frequently and with lower diversity than humans, but their refactorings tend to affect larger code regions. Merged agent-authored PRs also show a higher prevalence of code smells, although median changes in most static maintainability metrics are minimal. Repository context matters: language and repository popularity show clearer differences than domain alone. Post-merge, agent-introduced refactorings are generally retained at rates comparable to human-authored refactorings, but files touched by agents receive more follow-up commits and show greater early volatility in some indicators. Overall, our findings suggest that agent and human PRs differ more in refactoring behavior than in maintainability-related measures, pointing to refactoring scope, smell changes, and follow-up activity as the main cues for reviewing agent contributions.
