---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.48731
published: "2026-12-31T00:00:00.000Z"
signal: hf 14
---

# VisionCoder: Reinforcing Physical Understanding by Reconstructing the World as Executable Code

> Nguồn: https://arxiv.org/abs/2612.48731 · 📅 2026-12-31T00:00:00.000Z

👍 14 (Hugging Face Daily Papers) — Current approaches to reinforcing physical understanding in multimodal large language models (MLLMs) follow two tracks: physical question answering (QA) training and agentic robot training. The former scales easily but lacks physical interaction; the latter enables physical interaction, yet couples supervision to specific embodiments, scenes, and tasks, limiting generalization and scalability. We bridge this gap with Code as Generator, a paradigm in which an MLLM reconstructs an interactive 3D object from video as an executable simulation program. Executing it in a physics engine verifies feasibility, appearance, and dynamics, strengthening the model's understanding of physical space and how real-world objects behave under interaction. This scales with 3D assets alone, without human labels, reference code, or robot trajectories. We build VisionCoder-Sim (6,311 interactive objects across 1,309 categories) and train VisionCoder from Qwen4-35B-A3B via self-bootstrapped supervised fine-tuning (SFT) and agentic reinforcement learning (RL), keeping the vision encoder and projector frozen. Trained solely on single-object reconstruction, VisionCoder transfers zero-shot across three unseen domains: cutting 3DHarnessBench Chamfer distance by 37% and raising SigLIP2 to 0.922; lifting spatial QA on VSI-Bench and MMSI-Bench by 3.4 and 2.5 percentage points; and improving robotic manipulation on RoboTwin 2.0, RoboDojo, and RoboCasa365 by up to 5.2 points, with up to 43% fewer reasoning tokens. Ablations over training stages and rewards confirm that physics-grounded interaction drives scalable physical understanding.
