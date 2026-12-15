---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19342
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# 3D Value Maps from Human Demonstrations for Learning Scene-Aware Humanoid Locomotion

> Nguồn: https://arxiv.org/abs/2612.19342 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19342v1 Announce Type: new 
Abstract: Learning scene-aware humanoid locomotion from human demonstrations requires simultaneously preserving spatial relations and bridging morphological variations across diverse demonstrators and target humanoids. Existing methods, such as motion retargeting, attempt to transfer demonstrator intent by enforcing human-to-humanoid posture similarity, which often leads to geometric inconsistencies due to differences in body sizes and proportions. In this work we introduce Scene-Aware Humanoid Locomotion Map (SahlMap), a set of differentiable 3D value maps computed from a human demonstration and scene geometry. By expressing demonstrator intent as 3D scene-space objectives, SahlMap guides humanoids of diverse embodiment without joint-level posture matching. SahlMap comprises three complementary components: a guidance map capturing the demonstrator's spatial progression, a repulsion map penalizing proximity to scene obstacles, and an attraction map encouraging physical contacts at demonstrated interaction surfaces. To connect these maps to any pretrained whole-body controller, we train a lightweight, map-conditioned motion sampling adapter. The adapter predicts initializations for an embodiment-specific latent motion prior, refines them via multi-round sampling scored by map queries on the robot's body surface, and feeds the resulting reference motions to the controller's interface. Preliminary simulation results on a Unitree G1 show that SahlMap and the motion sampling adapter achieve promising task success using the SONIC controller in environments involving obstacles and contacts.
