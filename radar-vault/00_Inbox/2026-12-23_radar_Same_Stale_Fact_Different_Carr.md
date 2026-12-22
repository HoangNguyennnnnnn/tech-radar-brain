---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.33355
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Same Stale Fact, Different Carrier: Where Outdated Repository Context Misleads Coding Agents

> Nguồn: https://arxiv.org/abs/2612.33355 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.33355v1 Announce Type: new 
Abstract: Coding agents read several kinds of prose in a repository: an instruction file such as AGENTS.md, the README, docstrings and inline comments. Any of these can fall out of date. We hold one stale sentence constant per task and move it between these four carriers, on 24 bug-fix tasks from eight Python repositories, with accurate-note and no-note controls, three Claude models in one harness, and an analysis plan fixed before the runs (1,608 runs). The planned primary test, whether the stale value reaches the final patch more often from AGENTS.md than from an inline comment, was not significant (+12.5 points, 95% CI 0 to 25, p = 0.25): the effect was confined to 3 of 24 tasks, where it occurred in every replicate. On the planned secondary outcome, detected stale influence (the stale value in the patch, or a detected search for the stale name), AGENTS.md exceeded the comment by 33 points on Haiku 5.5 and 38 on Sonnet 5.5; the Sonnet contrast survives multiplicity correction (adjusted p = 0.015) and the Haiku contrast is borderline (0.029 as first scored, 0.059 after a scoring fix). The stale comment appeared in the agent's tool output in over 94% of runs. In exploratory analyses, every patch containing the stale value came from a silent-drift task (a changed exception type, warning class or naming rule); 25 of these 39 patches failed the upstream tests, and all 25 passed once only the stale token was replaced. Agents opened the README in at most 12.5% of runs, so that carrier is effectively untested. We observed no reduction from a one-sentence "trust the code" instruction and no evidence that a larger model is more robust, both in small arms. The harness loads AGENTS.md into the system prompt, so the results describe carriers as this harness delivers them and do not separate a file's authority from its position.
