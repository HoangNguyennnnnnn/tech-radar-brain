---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03100
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# WAVE-Nav: Weather-Aware Visual Forecasting for UAV Object Navigation

> Nguồn: https://arxiv.org/abs/2612.03100 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03100v1 Announce Type: new 
Abstract: UAV object navigation with image-specified goals guides drones toward target objects, supporting tasks such as search and rescue and infrastructure inspection. In real-world applications, UAVs often operate under adverse conditions such as rain, snow, fog, and low light, which severely affect visual perception and path planning. Existing methods mainly restore degraded observations or adapt perception and decision-making using current weather cues. However, they do not explicitly forecast how visual degradation evolves under candidate UAV actions. To address this issue, we propose WAVE-Nav, a weather-aware world model that predicts future visual conditions to guide UAV navigation. First, we introduce a Static-Dynamic Weather Representation to capture current visual degradation and its temporal changes. Second, we develop a Scene-Weather Joint World Model to predict future scene and weather features under candidate actions. Third, we design Weather-Aware Action Evaluation to select actions based on predicted weather changes, goal progress, and geometric constraints. We also introduce AW-UON, a dataset with over 25,000 trajectories across 19 environments under single and mixed adverse conditions. Experiments show improved navigation success and fewer collisions compared with evaluated baselines, while real-world UAV tests further demonstrate its practical potential. Our code and dataset will be publicly available.
