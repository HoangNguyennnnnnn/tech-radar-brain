---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12633
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Observation-Guided Coordination of Geometry and Local VLA Policies for Long-Horizon Manipulation

> Nguồn: https://arxiv.org/abs/2612.12633 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12633v1 Announce Type: new 
Abstract: Long-horizon manipulation requires deciding when a local action has made enough progress to transfer control between executors. Building on HexaShell, we introduce a stateful agentic execution harness that coordinates geometric tools and a local vision-language-action (VLA) policy through observation-guided handoffs. A single code-writing planner connects target localization, geometric preparation, VLA contact and extraction, visual review, transport, placement, and outcome verification. A visual Monitor inside the VLA tool separates candidate capture from verified extraction and checks placement readiness before release. Approved release is followed by explicit gripper-opening completion and planner inspection of object support. Handoffs use RGB observations and robot proprioception rather than simulator contact truth. Position memory and adapted task skills provide persistent context and execution guidance. Across 50 RoboCasa tasks with 30 retained episodes per task, the Monitor hybrid achieves 85.60% success with adapted skills and 66.13% without task-specific notes. An overlapping extension to 39 episodes per task yields 85.95% and 66.56%, respectively. In the 30-trial cohort, adapted skills reduce mean VLA calls by 15.5% and control steps by 11.1%. The VLA tool path accounts for most recorded tool-call wall time, including visual checks and opening completion, while geometry contributes more control steps. Existing skills comparisons, tool traces, visual-check records, and token-cost analysis characterize executor cooperation. We report infrastructure-error replacement and state-matching sensitivity, and interpret the results as evidence for the implemented coordination workflow and task-guidance package.
