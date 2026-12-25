---
type: rss-capture
created: 2026-12-25
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.37754
published: "2026-12-23T00:00:00.000Z"
signal: hf 5
---

# EgoUniVerse: Unified Egocentric World Modeling via Video-Like Embodied Representations

> Nguồn: https://arxiv.org/abs/2612.37754 · 📅 2026-12-23T00:00:00.000Z

👍 5 (Hugging Face Daily Papers) · code: https://github.com/KyungWonCho/EgoUniVerse — In an egocentric video, the wearer's motion shapes both the camera trajectory and the visual observations, inherently coupling video, camera, and full-body motion. We present EgoUniVerse, a unified egocentric world model that jointly models video, metric head-camera trajectory, and gravity-aligned full-body motion. A single model handles three tasks: it generates all three signals from only a first frame and a text prompt, recovers camera and body motion from a video alone, and synthesizes video that follows a given camera and body motion. Our key idea is to represent camera and body pose as video-like 2D maps. We introduce a canonical body map that stores the full body, including the parts outside the view, and process the maps with an embodied tower coupled to a pretrained video transformer to leverage its strong priors. We further apply flow matching on the manifold of camera and body poses, tightly coupling the three signals through these maps. On NymeriaPlus and Ego-Exo4D, EgoUniVerse outperforms specialized estimators and video generators in reconstruction and simulation and generates consistent video, camera, and body motion.
