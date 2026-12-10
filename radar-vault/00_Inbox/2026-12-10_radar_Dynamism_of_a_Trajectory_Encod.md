---
type: rss-capture
created: 2026-12-10
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.13884
published: "Thu, 10 Dec 2026 00:00:00 -0500"
---

# Dynamism of a Trajectory: Encoding Coarse Intent into the Source of Flow-Matching Policies

> Nguồn: https://arxiv.org/abs/2612.13884 · 📅 Thu, 10 Dec 2026 00:00:00 -0500

arXiv:2612.13884v1 Announce Type: new 
Abstract: Robot policies are often trained on a relatively small corpus of demonstrations of a few tasks. In such low-data regimes, generative policies do not need to learn how their embodiments move because reproducing demonstrated trajectories is enough to fit the data. As a result, such policies tend to be competent only along those routes. To make best use of limited demonstrations, we separate where the robot goes from how it moves by writing the coarse motion of an action chunk into the source noise of a flow-matching policy. We fix an orthonormal basis whose coordinates, which we call the \textit{command}, represent displacement over time, and replace the component of the sampled Gaussian noise along this basis with the command. The command is constructed to be unchanged along the training path and absent from the regression target, leaving the flow to learn the residual, fine motion. A learned head predicts the command by default, an external planner or human operator can override it, and a scalar input sets how closely the policy follows it. On quadrotor gate navigation in simulation under visual shift, our policy improves success on the demonstrated tasks from 45\% to 73\% with $\pi_0$ and from 58\% to 92\% with $\pi_{0.5}$. Sketched commands steer the policy through out-of-distribution maneuvers such as orbits and figure-eights, in simulation and on hardware. Finally, we show a preliminary demonstration in which an agent pilots the policy by approving or overriding its proposed commands.
