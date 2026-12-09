---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12567
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# Task-Level Compute Energy of Asynchronous VLA Execution: A Preregistered Real-Robot Study

> Nguồn: https://arxiv.org/abs/2612.12567 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12567v1 Announce Type: new 
Abstract: Asynchronous execution lets a vision-language-action (VLA) policy compute its next action chunk while the robot keeps moving, removing the waits of blocking execution. Whether this lowers compute energy on a real robot, with failed attempts counted, is an open question. We compare blocking with fixed-grid asynchronous execution of a fine-tuned $\pi_{0.5}$ policy on a Jetson Thor driving an SO101 arm in a pick-and-place task at a 50 ms action period, measuring compute-platform input energy over whole attempts. In a preregistered study with automatic completion detection and 246 paired blocks, the Hodges-Lehmann paired difference was -144 J per attempt (95% interval -174 to -112), and mean energy was 20% lower where both attempts completed on the first pass. The total-energy ratio was 0.92 (0.82 to 1.04, including one). Timeouts made up 17% of attempts under each contract but accounted for about half the energy. A descriptive model attributes most of the first-pass saving to the removed wait and the higher cost of asynchronous timeouts to additional requests. At the measured costs, mean energy breaks even if asynchronous execution times out 3.9 percentage points more often.
