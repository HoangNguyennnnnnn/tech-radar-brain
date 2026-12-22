---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30369
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Learning Occlusion-Aware Driving with Self-Play: Seeing Less Does Not Teach More

> Nguồn: https://arxiv.org/abs/2612.30369 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30369v1 Announce Type: new 
Abstract: Self-play reinforcement learning has emerged as a viable approach to train performant autonomous driving policies in object-level simulation. Many such policies are trained with full visibility, and even where occlusion is modeled, it remains unclear whether this prepares them for hidden traffic. We present a systematic study of geometric occlusion in self-play driving and analyze whether restricting visibility during training suffices for learning safe behavior under partial observability. Starting from the Waymo Open Motion Dataset scenes and the PufferDrive simulator, we train policies with and without occluded observations and phantom vehicles: scripted cars spawned outside the ego's view that approach it along lanes. On standard validation scenes, restricting visibility barely affects performance, yet the same policies collide in up to 40% of left-turn and parked-car scenarios with hidden conflicts. Occluding observations during training does not remove these failures, whereas training with artificially injected phantom vehicles reduce them consistently, even when surrounding traffic is not controlled by the same policy. The kinematic model also matters for handling occlusion, we evaluate two implementations. aggregate benchmarks can thus overstate robustness to occlusion, and safe driving under partial observability requires exposing policies to consequential hidden encounters, not merely limiting what they see.
