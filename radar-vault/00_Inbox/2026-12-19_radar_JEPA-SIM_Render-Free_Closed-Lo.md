---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.27831
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# JEPA-SIM: Render-Free Closed-Loop Driving Simulation

> Nguồn: https://arxiv.org/abs/2612.27831 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.27831v1 Announce Type: new 
Abstract: Closed-loop driving simulation requires observations that respond to a driving policy's executed actions. Rendering camera images and re-encoding them incurs repeated computation and can introduce reconstruction artifacts into the policy's inputs. We present JEPA-SIM, a render-free simulator that predicts multi-camera features directly while keeping the downstream driving model frozen. Following the principle of joint-embedding predictive architectures (JEPA), the predictor learns from real-image features produced by the same frozen encoder, conditioned on feature history, executed ego motion, and camera-space agent and map layouts. We train the predictor on its own predicted histories to expose it to accumulated errors during closed-loop rollout. On nuScenes and OpenScene, JEPA-SIM improves open-loop planning consistency over rendering-based simulators, with $10$-$18\times$ faster observation generation on nuScenes and $8$-$26\times$ on OpenScene. In closed-loop autoregressive rollouts against the driving model's real-vehicle trajectories, it achieves the lowest error on six of seven consistency metrics and an $8\times$ observation-generation speedup.
