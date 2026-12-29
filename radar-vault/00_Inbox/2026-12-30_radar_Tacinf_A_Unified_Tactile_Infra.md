---
type: rss-capture
created: 2026-12-30
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2611.29240
published: "Tue, 29 Dec 2026 00:00:00 -0500"
---

# Tacinf: A Unified Tactile Infrastructure for Robot Manipulation

> Nguồn: https://arxiv.org/abs/2611.29240 · 📅 Tue, 29 Dec 2026 00:00:00 -0500

arXiv:2611.29240v2 Announce Type: replace 
Abstract: Force-aware manipulation requires robots to infer appropriate interaction forces from task context and tactile feedback. We present Tacinf, a low-cost, open-source infrastructure for adapting foundation models to predict robot actions and fingertip forces from language, vision, and touch. Tacinf integrates tactile simulation and benchmarking (Tabero), vision-tactile-language-action (VTLA) policy learning, handheld data collection with the deployment gripper (Tacumi), and task-aligned sim-to-real evaluation (Taco). After fine-tuning solely on tactile simulation data, the best-performing policy achieves zero-shot transfer to real-robot pick-and-place tasks with a mean success rate of 98.3%. Across eight policy variants, mean task success rates are strongly correlated between simulation and the real robot (Pearson r=0.998, mean maximum rank violation MMRV=0.010). For the four policies with the highest real-robot success rates, mean grip force is higher under firm than gentle instructions on all three tasks in both domains. In additional real-robot experiments involving articulated and deformable objects, rotational feedback improves torque tracking during knob turning, and grip-force feedback raises the towel-folding score from 3 to 7 out of 10. When both object positions and instances are randomized, combining teleoperation, simulation, and Tacumi data raises mean real-robot task success from 20% with teleoperation alone to 60%. These results demonstrate the effectiveness of integrating multi-source tactile data, force-aware policy learning, and closed-loop control for robot manipulation.
