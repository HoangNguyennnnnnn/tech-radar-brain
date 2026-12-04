---
type: rss-capture
created: 2026-12-04
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.03472
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# World-as-Prompt: Rewriting Robot Observations for Robust Policy Execution

> Nguồn: https://arxiv.org/abs/2612.03472 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.03472v1 Announce Type: new 
Abstract: Vision-language-action (VLA) and world-action model (WAM) policies can fail at familiar tasks when lighting, sensor noise, object color, or workspace texture changes. Collecting action-labeled trajectories and retraining policies across visual conditions is time-consuming. Even a policy trained on individual variations may fail on new combinations. Agent or planner wrappers still leave the shifted observation in the control loop. We introduce World-as-Prompt (WAP), which uses an in-domain reference image and a structured appearance description to specify the visual world a frozen policy expects. A world-to-world translator combines this prompt with depth estimated from the current view to render an RGB observation in the policy's training domain without new action labels or policy updates. We implement WAP with a pretrained 38B generator and evaluate it on RoboTwin2.0 Clean2Random, on held-out trajectories from LIBERO-Plus configurations used in translator training, and on a real robot folding cloth under unseen visual conditions. In closed-loop trials, WAP improves task success for every VLA and WAM tested with the translator, with gains ranging from 10.3 to 53.3 percentage points. Our error analysis identifies inaccurate depth estimates, distorted gripper-object contact geometry, and incomplete appearance translation as recurring sources of failure. The current translator adds 7-9 seconds per policy query. Because WAP operates on the RGB observations that robot policies already use, a single translator serves different VLA and WAM architectures without policy-specific fine-tuning or additional action-labeled demonstrations. Together, these experiments demonstrate the feasibility of WAP's central idea and highlight observation rewriting as a promising direction for future research on extending learned robot skills to new visual environments.
