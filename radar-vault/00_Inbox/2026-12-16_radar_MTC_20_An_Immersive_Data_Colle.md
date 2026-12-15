---
type: rss-capture
created: 2026-12-16
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.19352
published: "Tue, 15 Dec 2026 00:00:00 -0500"
---

# MTC 2.0: An Immersive Data Collection System for Humanoid Tasks in Cluttered Spaces

> Nguồn: https://arxiv.org/abs/2612.19352 · 📅 Tue, 15 Dec 2026 00:00:00 -0500

arXiv:2612.19352v1 Announce Type: new 
Abstract: For humanoid robots to be deployed in cluttered real-world environments, they must tightly coordinate their whole-body movements with hand-object interactions---for example, crawling on the floor to reach an object under a sofa. Learning to perform such tasks from humans requires demonstrations that pair accurate environment geometry with whole-body motions, including articulated hand movements. Existing data collection systems struggle to acquire such data at scale: in-the-wild capture relies on egocentric video or wearable trackers, which suffer from noisy geometry estimation and sparse pose tracking, whereas high-precision motion capture is either scene-agnostic or relies on costly physical scene construction. To overcome these limitations, we introduce Moving Through Clutter (MTC) 2.0, a VR-based data collection system that immerses human demonstrators in everyday household environments synthesized from real-world reconstructions, while recording whole-body and hand motions via high-precision motion capture. To minimize the embodiment and viewpoint gaps between human demonstrations and target humanoids, MTC 2.0 rescales the virtual environment according to the human-to-humanoid height ratio during data collection; after data collection, it can render visual observations on demand from arbitrary onboard camera viewpoints with the robot's own body in view. We further develop a motion retargeting and reinforcement learning pipeline that adapts individual human demonstrations collected by MTC 2.0 into specialist whole-body humanoid policies capable of both collision-free locomotion and precise, contact-consistent hand-object interactions. We expect this system to substantially lower data collection costs and facilitate the training of generalist humanoid policies for real-world deployment, especially in cluttered and complex environments.
