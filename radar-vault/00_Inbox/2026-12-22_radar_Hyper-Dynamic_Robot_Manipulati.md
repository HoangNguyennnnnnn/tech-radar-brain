---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.29536
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# Hyper-Dynamic Robot Manipulation

> Nguồn: https://arxiv.org/abs/2612.29536 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.29536v1 Announce Type: new 
Abstract: Humans learn reactive skills like catching a ball in two parts: they first learn how a thrown ball flies, then practice moving their own hands to meet it. Getting robots to succeed at these tasks requires a similar process. However, manipulation is usually trained as one visuo-motor skill, by imitating demonstrations teleoperated by human experts. In hyper-dynamic tasks, the object moves at several meters per second, and the robot has a fraction of a second to react. A human expert teleoperating the robot cannot keep up, and the demonstrations miss much of the skill. We instead decouple visuo-motor learning, as people do. Until contact, the object's motion does not depend on the robot, so the robot learns these scene dynamics by watching. The robot then learns its actor dynamics by practice, with reinforcement learning in a physics simulator. Without demonstrations teleoperated by a human expert, our ExoDyn policy catches 65% of balls thrown from 6 meters away, blocks 80% of lightsaber swings, and completes 94% of handovers from a walking person, achieving better-than-teleoperation quality success. Vision-language-action models fall far behind on all three skills, and baseline RL policies trained on hand-designed physical parameters catch less than half as many balls. Project webpage: https://exodyn-robot.github.io/
