---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30257
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# STANCE: Contact-Routed World Models for Differentiable Humanoid Control

> Nguồn: https://arxiv.org/abs/2612.30257 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30257v1 Announce Type: new 
Abstract: Differentiable world models promise sample-efficient humanoid control, yet stiff analytical contacts trigger stick-slip gradient spikes. Outside massive fixed-surface simulation, learned models, even grey-box rigid-body hybrids, instead suffer gradient exploitation: policies score high in imagination yet collapse in execution. A key structural cause is the unactuated floating base, whose momentum changes only via gravity and ground contacts. Because black-box networks and existing grey-box hybrids decouple base forces from supporting limbs, gradients outside visited states invent virtual pelvis forces or unphysical leg loads. We therefore propose STANCE, a contact-routed world model restricting internal residuals to actuated joints and external forces to ground-contact sites. Site forces decay smoothly in air, push only upward, and obey surface friction, coupling base momentum to stance limbs without stick-slip spikes. Across MuJoCo and Drake, STANCE curbs low-data exploitation over unconstrained networks, ensembles, post-hoc projections, and analytical contacts, reaching target multi-clip accuracy in half the samples and comparable wall-clock time. Controlled replay scaling further shows that while closed-loop recovery rollouts stabilize unconstrained models on a visited flat surface, varied-friction training still fails on unseen ice, where zero-data adaptation requires an analytical friction cone. Finally, STANCE resists collapse when fine-tuning on one minute of dynamics-shifted data and supports dynamic-kick rollouts, zero-data stiffness edits, and cross-gait generalization on offline real-humanoid logs.
