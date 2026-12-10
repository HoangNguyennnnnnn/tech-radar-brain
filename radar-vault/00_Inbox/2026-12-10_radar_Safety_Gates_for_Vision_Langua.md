---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14401
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Safety Gates for Vision Language Agents That Act on Screenshots

> Nguồn: https://arxiv.org/abs/2612.14401 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14401v1 Announce Type: new 
Abstract: Vision language agents that control computers from screenshots often click the wrong element. Existing guardrails check clicks before execution, yet report benchmark accuracy without bounding executed error rates and call a slow vision language model on every step. We study a two-stage visual gate that executes a click or holds it for user confirmation. A fast image-text encoder inspects local crops to resolve clear cases directly, deferring only borderline clicks to a single-pass visual verifier. Using Learn then Test on a calibration split, we select routing thresholds jointly so executed unintended clicks stay below a chosen risk limit with high probability. On ScreenSpot-v2 click grounding (ordinary misclicks rather than labeled harms, analyzed overall and on state-modifying instructions), the calibrated cascade enforces its risk limit across repeated calibration draws where naive thresholding and expected-risk conformal risk control frequently exceed the target, while skipping most verifier calls and lowering confirmation friction with a stronger verifier. Under shift, the guarantee breaks on dense web pages and task-echoing pop-ups; target recalibration restores the bound under pop-ups only by holding nearly every click, halting autonomy rather than solving the attack.
