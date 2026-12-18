---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28310
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# PianoDream: Sample-Efficient Dexterous Piano Playing through Differentiable World Models

> Nguồn: https://arxiv.org/abs/2612.28310 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28310v1 Announce Type: new 
Abstract: Bimanual piano playing is a demanding test of dexterous manipulation. Reinforcement learning for this task typically trains a separate model-free policy for each piece over millions of environment steps, and the contact physics it acquires remains implicit in a value function tied to that piece's score. Different pieces, however, share the same hand and key dynamics and differ only in the score, which also specifies the reward directly. We introduce PianoDream, a differentiable world-model reinforcement learning method that learns a single score-independent model of these dynamics and turns a score into motion by differentiating its reward through a few predicted steps. Three designs adapt it to contact-rich control: idle fingers are prepared before their notes, short rollouts cover the near-term effects of each action, and state values are learned at real states for the current policy. Across the 12 ETUDE-12 pieces, PianoDream reaches a mean F1 of 0.785, compared with 0.561 for DroQ, scores higher on every piece, and reaches 0.522 after only 64k environment steps, compared with 0.122. One multi-piece PianoDream policy plays ten held-out pieces zero-shot with F1 0.516, compared with 0.270 for DroQ. Our analysis bounds the policy-gradient error by model and critic errors, explaining why a few model steps from real states suffice and why experience transfers across pieces only with reachable goals.
