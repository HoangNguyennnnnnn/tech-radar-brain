---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32225
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# ShiftBack: Coordinated Spatial and Visual Correction for Imitation-Learned Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.32225 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32225v1 Announce Type: new 
Abstract: In robotic manipulation, imitation-learned policies typically perform well in in-distribution (ID) layouts but struggle with out-of-distribution (OOD) object configurations. Adapting these policies to new layouts often requires substantial additional data collection and policy retraining, even when the manipulation task remains unchanged. We propose ShiftBack, an inference-time method that brings the inputs of a frozen manipulation policy back within its training distribution through inexpensive, coordinated corrections to the robot's starting pose and visual observations. ShiftBack first extracts spatial references for grasping and placement from gripper events in the original demonstrations. At test time, we use an open-vocabulary object detector (OWLv2) to localize the target object and placement destination, and estimate their spatial displacements using a calibrated third-person camera and the demonstrated grasp and release heights, without requiring depth sensing or additional manual annotations. Based on the estimated displacement, we reposition the robot arm's starting pose and translate the third-person images to align the target object with its location in the demonstrations. Once the object is grasped, the same procedure is applied to the placement destination. Across the four LIBERO-Pro relocation suites, ShiftBack substantially improves the OOD success rates of frozen $\pi_{0.5}$ from 16/46/34/7\,\% to 74/70/50/17\,\% with no measurable loss on ID layouts, with gains extending to four other manipulation policies. On a real Franka robot, ShiftBack increases successful trials from 1/10 to 7/10 under object relocation and from 0/10 to 7/10 under placement-target relocation, without additional demonstrations or retraining. Code and videos: https://github.com/ThoughtToTorque/ShiftBack.
