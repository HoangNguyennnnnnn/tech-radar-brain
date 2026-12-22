---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30436
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# HeyCine: Language-Directed Embodied Cinematography via Progress-Grounded Relational Control

> Nguồn: https://arxiv.org/abs/2612.30436 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30436v1 Announce Type: new 
Abstract: We study language-directed embodied cinematography, where a physical camera autonomously films a moving subject from a plain-language shot. Such a shot demands steady progress and real-time reaction to unpredicted subject motion and platform lag, yet open-loop planners lose the subject and numeric-goal controllers stall when intent changes mid-shot. We introduce HeyCine, a progress-grounded relational control framework that keeps shot progress and real-time correction separate. Its vision-language planner reads the language shot, past frames, and a coarse progress estimate, predicting short-horizon camera-subject relation changes without relying on elapsed time. Grounding turns these changes into concrete targets, re-anchoring them to live views and locking distance and height when instructed. Those targets drive a residual flight policy trained to recover from abrupt switches and a fast gaze loop; together they keep the subject in frame. The framework is trained on CineKite-1M, a 28-hour synthetic flight dataset (810K+ verified clips) from our automated closed-loop pipeline, and evaluated on our CineKite benchmark across 35 shot categories. Across 14 unseen high-fidelity scenes, HeyCine reaches 97.2% direction consistency on single-shot episodes, with 11-21x lower jerk than privileged numeric-goal controllers. Under mid-shot switches, it also outperforms numeric-goal MPC on all six metrics.
