---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.21953
published: "Fri, 25 Dec 2026 00:00:00 -0500"
---

# Facts, Guidance, Execution: What an LLM Needs to Find Behavioral Inconsistencies in State Machine

> Nguồn: https://arxiv.org/abs/2612.21953 · 📅 Fri, 25 Dec 2026 00:00:00 -0500

arXiv:2612.21953v2 Announce Type: replace 
Abstract: Engineers construct state machine models from textual business descriptions. Unclear descriptions or misunderstandings may cause inconsistencies between a model and its description. We focus on behavior within a single region, where a large language model (LLM) may miss inconsistencies across transitions when directly comparing a model with its description. We propose iFAGE (inconsistency uncovering with FActs, Guidance, and Execution), an agent harness that supports LLMs in discovering behavioral inconsistencies in state machines through facts, guidance, and execution. Through model analysis, iFAGE provides the LLM with explicit facts about states, transitions, and path relations. It then guides the LLM with rules for generating structural and behavioral candidates separately and uses the results of applicable checks to support semantic review and report selection. Based on the publicly available data set, we evaluate iFAGE using four LLMs on 54 description--state machine pairs. Compared with the baseline of direct discovery by the same LLM, iFAGE increases the overall recall by 19.08--21.15% on all four LLMs, the L2 recall by 24.79--42.74%, and precision by 7.02--25.55% on three of them. The ablation experiments show that facts enable LLMs to propose candidates involving cross-transition relations, guidance keeps local-relation issues from being lost and intercepts incorrect statements about the model, and execution feedback filters out reports with a higher error rate.
