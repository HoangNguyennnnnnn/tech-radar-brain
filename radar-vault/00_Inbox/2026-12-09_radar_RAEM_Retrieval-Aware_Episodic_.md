---
type: rss-capture
created: 2026-12-09
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.12668
published: "Wed, 09 Dec 2026 00:00:00 -0500"
---

# RAEM: Retrieval-Aware Episodic Memory with Hindsight Credit Assignment for Long-Horizon Robotic Manipulation

> Nguồn: https://arxiv.org/abs/2612.12668 · 📅 Wed, 09 Dec 2026 00:00:00 -0500

arXiv:2612.12668v1 Announce Type: new 
Abstract: Long-horizon manipulation requires acting on information that is no longer visible in the current observation. We study episodic memory for hierarchical vision-language-action policies, in which a high-level model retains keyframes and retrieves them for later decisions. Prior systems organize memory as a flat buffer and use task-agnostic heuristics to decide what to store, without considering whether a frame will later be useful. We present RAEM (Retrieval-Aware Episodic Memory), built on two ideas. First, keyframe images remain the primary episodic evidence, while policy-generated labels and fixed text and visual representations form a lightweight semantic index that consolidates frames by meaning rather than temporal proximity and retrieves relevant images on demand; capacity-based eviction bounds the bank. Second, we formulate keyframe write and release decisions as reinforcement learning actions. An RL hindsight reward retroactively credits a write when its stored frame is retrieved in a successful later segment, while a storage cost encourages selective retention. We evaluate RAEM on two benchmarks with complementary long-horizon memory demands: RoboMemArena contains 26 tasks across four memory-dependent categories, while RoboMME standardizes 16 tasks spanning temporal, spatial, object, and procedural memory. The complete system improves over the strongest benchmark baselines: it achieves 50.0% TSR / 63.1% CSR versus 38.5% / 55.2% on RoboMemArena, and 41.63% versus 29.00% under SimpleSG and 60.00% versus 42.38% under GroundedSG on RoboMME. On RoboCerebra, it further raises average success from 16.55% to 25.43%. Under matched comparison settings, our method outperforms symbolic and context-integrated perceptual-memory baselines.
