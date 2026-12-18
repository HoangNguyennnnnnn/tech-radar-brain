---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28206
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Identifiable but Not Followed: History-Based Source Reliance in LLM Agents

> Nguồn: https://arxiv.org/abs/2612.28206 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28206v1 Announce Type: new 
Abstract: Large Language Model agents using multiple information sources must infer source usefulness from past outcomes and rely on the more useful ones (history-based source reliance). Previous studies indicate that this ability degrades in current models, but at which stage and under what task conditions it fails is still under-explored. To locate the failure, we analyze the model's internal states and ask how the ability changes with task conditions. We use a controlled task in which sources make claims and subsequent observations reveal their correctness, and vary its properties. Besides behavior (whether the model follows the most useful source), we probe internal states for whether that source is identifiable (identification) and how far its decoded usefulness exceeds its strongest competitor's (usefulness margin). The three measures change in distinct patterns: identification does not necessarily track the margin, and behavior falls with the margin. Specifically, more sources or fewer revealed outcomes lower behavior and the margin but not identification, a narrower accuracy gap lowers all three, and a delay barely affects any. Using probes and activation patching, we further analyze why more sources lower behavior. We find a lost-amid-claims effect under a fixed claim order: the correctness of claims in the middle of each step's list is recorded more weakly, and their sources are followed less often. Strengthening these records with an oracle-targeted intervention partly improves behavior in Qwen2.5-7B but not in gemma-4 31B.
