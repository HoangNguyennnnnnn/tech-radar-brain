---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23672
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# Computed Torque Controls Any Chain Through Implicit Force-Sensorless Actuation Models

> Nguồn: https://arxiv.org/abs/2612.23672 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23672v1 Announce Type: new 
Abstract: Computed torque control improves tracking by accounting for multibody dynamics, yet most robots rely on position control because real transmissions, including gear reductions, introduce backlash, vibration, and friction that break the linear current-to-torque relation. Moreover, joint torque sensors add cost, reduce joint stiffness, and are infeasible for complex mechanisms, and many actuators expose only current or PWM inputs. We present a self-supervised learning framework that bridges computed torques and hardware commands without force/torque sensors. From closed-loop motion logs, we infer effective joint torques via an explicit dynamics model -- even a simplified kinematic chain -- and train an implicit actuation model that maps these torques and state context to raw actuator commands. We validate the framework across a current-controlled serial arm (OMY-F3M), a low-cost position-controlled arm (SO-101), and a low-cost coupled linkage hand (Amazing Hand). Deployed as feedforward with feedback, it reduces OMY-F3M tracking error by 61% on held-out handwriting and 78-81% at unseen speeds, while achieving 1.5-2.1 mm RMS tracking error on SO-101 and 1 mm on the linkage hand.
