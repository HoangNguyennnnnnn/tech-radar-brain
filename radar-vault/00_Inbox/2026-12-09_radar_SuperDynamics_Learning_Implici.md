---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12251
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# SuperDynamics: Learning Implicit Policies as Continuous-Time Action Functions

> Nguồn: https://arxiv.org/abs/2612.12251 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12251v1 Announce Type: new 
Abstract: Implicit policies encode structure in a learned function rather than prescribe each action separately. Yet a single representation must accommodate motions with different geometry and timing across tasks. We introduce SuperDynamics, which trains a vision-language model (VLM) to construct a local implicit policy at each replan. A hypernetwork maps the current observation to the weights of a time network that directly represents the solution of a continuous-time command ordinary differential equation (ODE). Trajectory errors backpropagate through this differentiable solution and the hypernetwork into the VLM, training the command dynamics and their generator together without controller-weight labels or gradients through the robot. In deployment, feedback closes the loop at replans; between them, the servo samples the same law on its own grid. This slow-fast architecture lets one VLM pass supply a batch of commands at the robot's usable control rate, without a fixed policy grid. On 927 held-out segments, SuperDynamics yields lower arm mean absolute error after three epochs than single-sample flow matching after ten. Swapping the generated weights between recordings at matched progress raises that error from 1.92{\deg} to 6.64{\deg}. Relative to discrete L1 regression, it reduces mean absolute third finite differences of the commands by 82.2% while lowering root mean square error and improving velocity agreement. Its fast path can feed new camera frames to the time network between VLM passes, resolving multimodal demonstrations by observation rather than by noise sampling as in flow matching.
