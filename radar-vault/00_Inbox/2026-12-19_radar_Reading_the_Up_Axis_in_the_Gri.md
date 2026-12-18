---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27774
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# Reading the Up Axis in the Gripper Plane: What Should a Vision-Language Model Report?

> Nguồn: https://arxiv.org/abs/2612.27774 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27774v1 Announce Type: new 
Abstract: A robot setting a grasped object down upright needs its up axis. When the object's symmetry plane lies near the plane midway between the finger pads, kinematics locate this gripper plane, and in a view of it the up axis is a line whose angle gives the rotation to upright. We ask how a vision-language model (VLM) should report that line: pointing at its two ends, or stating an angle, an angle against drawn guides, a left or right deviation, or the letter of one of several drawn candidate lines. Across seven untuned open VLMs, pointing reads the axis within 15 degrees a median of 21 to 31 points more often than any other format. After fine-tuning Qwen3.8-27B in three formats, pointing and stating the angle differ inconclusively and both lead the lettered lines by 14 to 17 points. Fine-tuned to point, this model reads 80 to 83% of nearly 800 simulated grasp states in eight shape classes, and, told which end is up, places 93 to 94% of the six upright classes' states that the true axis places upright, after a second, corrective reading. Mask geometry comes close only with each object's shape priors, two small models trained on the same data read at least 12 points fewer, and a reconstruction reader, its axis projected onto the plane, places 8.5 to 13.3 points fewer after the second reading.
