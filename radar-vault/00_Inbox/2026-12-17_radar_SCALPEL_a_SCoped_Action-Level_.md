---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23648
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# SCALPEL: a SCoped Action-Level Patching and Evaluation Loop for Robot Code Policies

> Nguồn: https://arxiv.org/abs/2612.23648 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23648v1 Announce Type: new 
Abstract: A robot policy is never finished at deployment. Every failure needs a fix, and every fix must be shown not to break what already worked. On physical robots, each check takes robot time, so verification can cost more than the repair itself. Code policies should make repairs local, since behavior is built from editable action functions. Whole-program refinement loses this advantage. In our simulated experiments on LIBERO, 73.3% of revisions modify functions other than the one that failed, and 46.7% break a previously passing case. Verification takes 73.1% of refinement time. We argue that the scope of verification should match the scope of the change. We present SCALPEL, a SCoped Action-Level Patching and Evaluation Loop. SCALPEL repairs only the responsible action and limits the patch to explicit physical applicability conditions. It then tests only the modified action and checks its output against the entry conditions of the next action. These tests cover the current failure and a risk-guided third of past successes, and all model weights stay frozen. We apply SCALPEL to three code-policy refinement systems on the LIBERO, LIBERO-PRO, and RoboDojo simulated benchmarks. It reduces average iteration time in all nine settings, by 12.0-58.1%, and raises task success in eight of them, by up to 9.3 percentage points. For COAP on LIBERO, iteration time falls from 289.0 to 121.2 min, a 58.1% relative reduction. Matching the scope of verification to the scope of the change thus cuts the cost of updating code policies without retraining any model.
