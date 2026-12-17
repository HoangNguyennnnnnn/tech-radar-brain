---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23809
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Learning to Walk from CAD: PPO-Based Locomotion Control for the PaiByTwo Biped

> Nguồn: https://arxiv.org/abs/2612.23809 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23809v1 Announce Type: new 
Abstract: We present a pipeline that turns a mechanical CAD assembly of a 1.32m bipedal robot directly into a learned walking controller. The single-file STL of the PaiByTwo biped is segmented into rigid links, and the servo pivot axes are located from the U-bracket geometry. The result is a MuJoCo model with five actuated joints per leg: hip yaw, hip pitch, knee, ankle pitch and ankle roll. A velocity-commandconditioned walking policy is then trained with Proximal Policy Optimization (PPO) in MuJoCo MJX, which simulates 8192 robots in parallel on one NVIDIA H100 GPU. The policy runs at 50 Hz and outputs joint position targets around a crouched nominal stance; these are tracked by simulated servo PD loops at 250 Hz. Its reward combines exponential velocity tracking, a phase-locked alternating foot-contact term driven by a 0.7 s gait clock, a foot air-time term and posture, effort and smoothness penalties. Training for 150M environment steps took 10.4 min at about 370 000 steps per second. In simulation the policy walks at 0.41 m/s against a 0.4 m/s command (RMS speed error 0.025 m/s) with a 0.70 s stride and 12% double support, using at most 23Nm of joint torque. It follows a mixed course of forward, turning, lateral and backward commands, and stays upright through three 0.5 m/s pushes, recovering commanded speed within 0.8 s after a sagittal push and 1.4 s after a leftward push. The trained network is exported to a dependency-free NumPy implementation, numerically identical to the training graph, for deployment on an NVIDIA Jetson Orin.
