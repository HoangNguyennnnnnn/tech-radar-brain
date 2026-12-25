---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.38303
published: "Thu, 24 Dec 2026 00:00:00 -0500"
---

# DexGauge: Benchmarking Dexterous Manipulation Beyond Task Success

> Nguồn: https://arxiv.org/abs/2612.38303 · 📅 Thu, 24 Dec 2026 00:00:00 -0500

arXiv:2612.38303v1 Announce Type: new 
Abstract: A robot can prevent an object from falling either by gripping it tightly from the start or by tightening its grip when tactile sensors detect slippage. Task success alone cannot distinguish between these strategies. We introduce DexGauge, a simulation benchmark for evaluating vision-tactile-language-action policies in dexterous manipulation. Seven tasks cover single-hand control, bimanual coordination, and manipulation of deformable objects. We provide 700 scripted demonstrations for two hand designs, LinkerHand L20 and O6. An independent evaluator tracks task progress and detects constraint violations through measurements of contact forces, object motion, and deformation. Across all 11 controllers on the O6 leaderboard, only cup stacking and ball grasping yielded successful trials, leaving success rates unable to distinguish controllers on the remaining five tasks. To examine how policies rely on touch, we conduct paired trials from identical initial states with tactile feedback intact or removed. In ten paired handover trials, an imitation policy never completed the transfer. With tactile feedback, the receiving hand secured the box in every trial. Without it, the two hands never supported the box together. In 20 paired slip recovery trials, removing tactile feedback increased the number of trials reaching every stage from 13 to 15. However, the number of trials with excessive initial grip force also rose from five to 20. The controller passed no trials after tactile feedback was removed, whereas a controller trained without touch passed four. These findings demonstrate how DexGauge reveals differences in manipulation strategies that task success alone cannot capture.
