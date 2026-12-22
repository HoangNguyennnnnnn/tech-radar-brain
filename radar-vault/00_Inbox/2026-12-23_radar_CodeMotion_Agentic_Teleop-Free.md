---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.32134
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# CodeMotion: Agentic, Teleop-Free Humanoid Loco-Manipulation Data Generation with Human Motion Priors

> Nguồn: https://arxiv.org/abs/2612.32134 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.32134v1 Announce Type: new 
Abstract: Humanoid visuomotor policies still learn each new loco-manipulation task from teleoperated demonstrations. Automatic data generators aim to remove this cost. They adapt a few teleoperated source demonstrations to new scenes, compose motions along a plan written by hand for each task, or execute human-motion clips through a motion tracker, and they typically need a seed demonstration or a per-task plan. What is still missing is a generator that needs neither, yet produces data from which a policy learns as well as from teleoperation. The key difficulty is that without teleoperation there is no demonstrated way to interact with each object and no hand-written division of the task into sub-tasks, so the generator must discover both itself. The generated episodes must also be learnable by a policy that sees only the robot's camera. We present CodeMotion, in which an LLM coding agent takes the operator's place. The agent splits the task into sub-tasks, prompts a human-motion model for how the robot moves, and searches for contacts that hold up under a trained policy's hand error. It then writes a program that joins these on a whole-body tracker, and the program's successful episodes become the training data. On the SIMPLE and LocoManiLab benchmarks, policies trained on CodeMotion data match or outperform policies trained on the same number of teleoperated episodes, while policies trained on data from other generators mostly succeed far less often.
