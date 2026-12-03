---
type: rss-capture
created: 2026-12-03
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.02720
published: "Thu, 03 Dec 2026 00:00:00 -0500"
---

# Learning from Failures via Privileged Self-Distillation in VLAs for Autonomous Driving

> Nguồn: https://arxiv.org/abs/2612.02720 · 📅 Thu, 03 Dec 2026 00:00:00 -0500

arXiv:2612.02720v1 Announce Type: new 
Abstract: Open-source vision-language-action (VLA) models for autonomous driving can make systematic errors on challenging scenarios, and additional supervised training can exacerbate these failures. Privileged self-distillation promises to convert information available at training time into improvements in a deployment-time policy. We introduce CritiqueWheel, a critique-privileged self-distillation framework that uses critiques of a model's failures as privileged supervision for trajectory-producing VLAs. After pretraining a driving VLA, we mine poor trajectory predictions and generate textual critiques with a VLM critic that diagnose each error using the ground-truth trajectory. We use the failed trajectory and critique as privileged context for a teacher, then distill its behavior into a student that receives only deployment-time inputs. To prevent the teacher from over-relying on information unavailable to the student, we introduce a privileged information bottleneck that regularizes it toward the original unprivileged VLA. We find that the most accurate privileged teacher is not the best distillation target, revealing a trade-off between exploiting corrective feedback and preserving distillability. Compared with continued supervised training, standard self-distillation, and variants without informative feedback, our method substantially improves downstream driving metrics. On the WOD-E2E benchmark, CritiqueWheel achieves state-of-the-art rater feedback score; on NAVSIM benchmarks, it improves pseudo-closed-loop planning across multiple VLA backbones and continues to improve over repeated cycles of failure mining. Our results demonstrate that self-distilling corrective critiques can turn privileged information available only during training into improved deployment-time policies, while showing that controlling teacher reliance on this information is important for effective transfer.
