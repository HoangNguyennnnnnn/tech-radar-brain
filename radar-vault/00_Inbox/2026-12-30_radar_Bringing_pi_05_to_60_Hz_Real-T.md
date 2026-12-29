---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.42549
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Bringing $\pi_{0.5}$ to 60 Hz: Real-Time Inference for Dynamic Dexterous Manipulation

> Nguồn: https://arxiv.org/abs/2612.42549 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2612.42549v1 Announce Type: new 
Abstract: Responding quickly to changes in tasks and objectives is a core capability of physical intelligence. It requires a model that can run inference and replan quickly, and a control system with the bandwidth to execute the fast trajectories the model plans.
In this work, we bring $\pi_{0.5}$, the most popular open-source vision-language-action model, to a 60 Hz replanning rate on an NVIDIA RTX 5090, a readily available edge inference device. This work focuses on supervised fine-tuning (SFT) and inference optimization of a pretrained $\pi_{0.5}$ model. Real-time inference runs on a single consumer-grade GPU, without online training or distributed computing.
The main contributions are as follows: (1) Through optimizations to the model and the inference stack, we compress the end-to-end inference latency of $\pi_{0.5}$ to P50 9.64 ms per call. (2) Sensors, model inference, and the controller are scheduled on a single fixed system clock, and a new inference request is issued every control period. (3) To increase the speed and bandwidth of the actuators, we develop a low-latency arm controller, used for data collection and for executing planned actions, with a P50 end-to-end tracking latency of 25.2 ms.
We validate the architecture on a highly dynamic throw-and-catch task: on a humanoid dual-arm workstation equipped with WUJI Hand 2 dexterous hands (20-DoF), a policy trained with SFT alone achieves a 99.7% success rate across 23,414 throws. The same architecture raises the execution rate of $\pi_{0.5}$ to 60 Hz and lets the model perform highly dynamic dexterous manipulation.
