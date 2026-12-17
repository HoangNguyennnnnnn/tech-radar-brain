---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23841
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# CR-Grasp: Dexterous Grasp Optimization via Differentiable Contact Refinement

> Nguồn: https://arxiv.org/abs/2612.23841 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23841v1 Announce Type: new 
Abstract: Recent dexterous grasp planners can predict diverse grasp poses from visual observations. However, perception errors or object motion can lead to a mismatch between planned grasps and actual hand-object contacts. Existing refinement methods use contact feedback during execution, but they regulate finger closure or contact forces without optimizing the grasp pose, require retraining for different hands and sensor layouts, or are limited to predefined contact features or two-finger grasps. To address these limitations, we propose CR-Grasp, a training-free dexterous grasp optimization framework that refines grasp poses using contact feedback during execution. By fixing the binary contact readings within each refinement iteration, CR-Grasp obtains a differentiable contact-based objective through forward kinematics and optimizes the wrist pose and finger joint angles toward force closure. A closed-loop grasping system then executes the optimized grasp and repeats the optimization with updated contacts. Real-robot experiments show that CR-Grasp improves the average success rate over open-loop execution by 34.7 to 39.3 percentage points across three grasp planners, compared with at most 9.3 for a force-regulation baseline with the same sensing. Without retuning, it raises the average success rate on a second dexterous hand from 55.7% to 90.0%, paving the way for reliable dexterous grasping with binary contact sensing.
