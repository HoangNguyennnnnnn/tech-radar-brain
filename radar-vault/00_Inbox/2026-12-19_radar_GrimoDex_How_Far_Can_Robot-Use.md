---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28344
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation?

> Nguồn: https://arxiv.org/abs/2612.28344 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28344v1 Announce Type: new 
Abstract: Recent work has shown that robot-use agents (RUA) can develop policies for gripper-based manipulation through online exploration and recursive self-improvement (RSI). Yet it remains unclear how far RUA can reach in dexterous manipulation across embodiments. A central challenge is that coordinating multiple fingers for stable manipulation requires physical knowledge of each dexterous hand, which varies across embodiments, and inference of contact states that vision alone cannot reliably reveal. To bridge this gap, we present GrimoDex, a physically grounded RUA framework for cross-embodiment dexterous manipulation that follows the code-as-policy (CaP) paradigm. Our key idea is to guide exploration across embodiments with physical knowledge while leveraging tactile feedback to refine policies. GrimoDex combines this knowledge with object-agnostic gestures and robot-agnostic primitives to discover object-centric grasps and accumulate reusable skills across tasks. At test time, the resulting policies run as standalone programs without demonstrations or language model calls. Across all 26 contact-rich bimanual tasks and 12 arm--hand configurations in Bench2Dex, GrimoDex achieves the state-of-the-art success rate of 80.3%, outperforming all the existing vision-language-action models, world action models, and RUA on the leaderboard. Our primary aim, however, is to understand what determines this performance. By tracing policy revisions across trials and conducting targeted ablations, we derive four insights into what enables and limits RUA in dexterous manipulation. At this early stage of RUA research, we hope our findings guide efforts to scale dexterous manipulation for agentic robots with fewer human demonstrations and that our programs can in turn generate demonstrations for cross-embodiment policy learning.
