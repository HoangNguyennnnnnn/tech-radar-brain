---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14365
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Principal Policy Refinement

> Nguồn: https://arxiv.org/abs/2612.14365 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14365v1 Announce Type: new 
Abstract: Robot policy refinement aims at improving a selected behavioral quality of a pretrained policy while retaining its other useful features. As excessive modifications to the policy can compromise these features, refinement is inherently subject to a tradeoff between achieving greater improvement and limiting intervention. Users may wish to explore this tradeoff at deployment time without heavy computation. Principal Policy Refinement (PPR) uses a scaled action correction field as a residual policy. This allows users to adjust the intervention magnitude through the scaling factor at deployment time without retraining. We choose the principal right singular function of the policy-to-value sensitivity operator as the correction field. This choice maximizes local improvement in the refinement objective value per unit intervention effort under user-specified metrics. We develop a data-driven method to approximate the principal direction from nominal-policy rollouts. In simulation and hardware experiments spanning humanoid control and dexterous manipulation, the learned refinements yield meaningful behavioral improvements, while largely preserving the original behavior.
