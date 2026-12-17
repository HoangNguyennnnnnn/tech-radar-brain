---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23635
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# SkillSkepticBench: Auditing Skill Applicability and Precondition Gating via Counterfactual Pairs

> Nguồn: https://arxiv.org/abs/2612.23635 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23635v1 Announce Type: new 
Abstract: Skills (SKILL.md) often boost pass rates; however, single-environment benchmarks cannot distinguish verified applicability from blind following. We introduce SkillSkepticBench, 35 counterfactual task pairs with byte-identical instructions and skills across applicable ($E_{\mathrm{app}}$) and inapplicable ($E_{\mathrm{inapp}}$) workspaces; Studies 2--3 evaluate DeepSeek-v4.1-Flash and Claude-Haiku-4.5 on 25 unedited pairs. Our pre-registered primary hypothesis---that zero-leakage probing beats execution scaffolding on $E_{\mathrm{inapp}}$---is not confirmed (Haiku $+12.0$ pp, $p_{\mathrm{Holm}} = 0.0625$; DeepSeek $-8.0$ pp, $p_{\mathrm{Holm}} = 0.3335$), and a 1,200-episode concurrency-controlled replication agrees. In pre-specified secondary analyses, standalone $E_{\mathrm{inapp}}$ drops are non-significant; DeepSeek's scaffolding gain ($+16.0$ pp, nominal $p = 0.0039$) recurs upon replication, while Haiku's $+28.0$ pp skill-by-environment interaction (nominal $p = 0.023$) was re-estimated at $+13.3$ pp (non-significant). Study 2's synergy failed to replicate after fixing serialization and budget-reporting bugs, underscoring the need for bug-audited, pre-registered agent ablations.
