---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29549
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Phase-Frame-Object: Pre-Execution Screening for One-Shot Imitation Learning in Robotic Manipulation

> Nguồn: https://arxiv.org/abs/2612.29549 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29549v1 Announce Type: new 
Abstract: One-shot imitation transfers a skill from a single demonstration to a new scene with different object poses. In object-centric transfer, the system estimates the boundaries of the demonstrated contact phases, the scene-to-robot frame transform, and the object and its pose for each phase. These estimates determine the trajectory. After contact, their errors are coupled with disturbances such as slip, so deviations do not reliably indicate which estimate was wrong. We therefore present Phase-Frame-Object (PFO), which checks temporal phase segmentation, frame alignment, and object binding before execution. The checks return dimensionless slacks, each zero at its acceptance boundary. PFO executes when their soft minimum is nonnegative, without per-deployment calibration. After a rejection, the slacks select the module to retry and the soft minimum ranks candidate object poses. On 451 real-world rollouts from seven multi-phase tasks, PFO predicted failure before motion with a mean AUROC of 0.969 and accepted 72.2% of rollouts on average, reducing the failure rate from 29.2% to 4.5%. With slack-directed re-binding, PFO accepted 82.3% on average at a 4.0% failure rate. Using one tenth of the time budget, PFO found acceptable bindings for nearly as many rejected rollouts as random restarts across all roles.
