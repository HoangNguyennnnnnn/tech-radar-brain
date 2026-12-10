---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.14488
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# ViewLA: Recovering Frozen VLA Performance through Active Camera Control

> Nguồn: https://arxiv.org/abs/2612.14488 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.14488v1 Announce Type: new 
Abstract: Vision-language-action (VLA) policies can fail familiar manipulation tasks when camera orientation or focal length changes. We propose ViewLA, a camera control framework that recovers task performance by aligning observations with the training camera geometry while keeping the VLA policy frozen. Assuming known training camera parameters and a fixed camera center, ViewLA uses the robot as a geometric reference. A lightweight prediction module reuses frozen VLA features to estimate image keypoint locations and a focal length correction factor, while proprioception provides the corresponding 3D keypoint positions. These measurements guide pan, tilt, and zoom control through PreAlign before manipulation and ChunkAlign during execution. Experiments with VLA policies across LIBERO suites show the highest average success for each policy under combined rotation and focal length perturbations, reaching 92.6-96.2% compared with 21.7-88.1% without correction. Through physical recapture, ViewLA also recovers task performance when both the gripper and target object are initially outside the external camera's field of view. These results show that active camera control can improve the robustness of frozen VLA policies.
