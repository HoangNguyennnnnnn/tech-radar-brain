---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32223
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# Act by Drawing: Robot Actions as Pixels for World Action Models

> Nguồn: https://arxiv.org/abs/2612.32223 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32223v1 Announce Type: new 
Abstract: Existing World Action Models (WAMs) adapt pretrained video generators to robot control by attaching separate action modules or action tokens during embodied post-training. Because low-level states and actions lie outside the pixel space, these designs break modality consistency with video pretraining, introduce unpretrained parameters, and tie the policy to a specific embodiment. We formulate robot control as pure video generation and introduce the action panel, a canonical image tile inside the video canvas that renders current proprioceptive states in conditioning frames and future 6-DoF end-effector poses in predicted frames. Representing both observations and actions as pixels keeps the pretrained video generator intact without separate action modules or non-visual losses, allowing actions to be decoded analytically from generated frames. The action panel partitions the tile into 3 patch-aligned spatial bands in a canonical robot coordinate frame, surviving video autoencoder compression with millimeter-level accuracy while unifying single-arm, bimanual, and handheld embodiments under a single video objective. Through embodied post-training across 9 heterogeneous manipulation datasets on a Wan2.2-5B backbone, our panel-only model reaches 88.1% on LIBERO-Plus, 75.8% across 6 real-world Franka tasks, and 58.3% across 3 bimanual Galbot tasks, outperforming the OpenWAM baseline (+6.4, +14.2, and +28.3) as well as prior VLA and WAM methods. Notably, in a held-out-skill study on FLUX 3, the panel nearly doubles the closed-loop success of native action tokens trained on the same data.
