---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.24042
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Strike and Release: Proximity-Guided Transient-Contact Control for Robotic Percussion

> Nguồn: https://arxiv.org/abs/2612.24042 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.24042v1 Announce Type: new 
Abstract: Robotic percussion requires precisely timed impacts followed by rapid mallet retraction to produce clear, repeatable tones. Contact-feedback strategies initiate retraction only after impact and are therefore affected by sensing and actuation delays, whereas fixed joint-position triggering is sensitive to calibration and tracking errors as well as variations in the relative geometry of the robot and instrument. To address these limitations, we propose a proximity-guided transient-contact framework that triggers retraction relative to the observed instrument surface. A wrist-mounted time-of-flight sensor monitors the final approach and generates a pre-contact event that reverses the commanded distal-joint velocity. Residual momentum completes the strike, while joint-space impedance control accommodates impact and geometric uncertainty. Minimum-jerk interpolation generates smooth transitions from the terminal configuration of one strike to the ready configuration of the next. We evaluated the framework on a Franka Research 3 robot performing five multi-note sequences comprising 1,580 commanded strikes. In the evaluated setup, the proposed method increased the aggregate strike success rate from 74.18% to 97.34% compared with a fixed joint-position-triggering baseline. Across 122 paired transitions, minimum-jerk interpolation reduced the median terminal joint-velocity root-mean-square (RMS) from 0.1553 rad/s to 0.0049 rad/s. These results demonstrate that pre-contact proximity triggering provides an effective execution primitive for repeated transient-contact percussion.
