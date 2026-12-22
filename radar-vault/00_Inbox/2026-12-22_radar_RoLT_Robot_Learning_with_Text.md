---
type: rss-capture
created: 2026-12-22
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.30082
published: "Mon, 21 Dec 2026 00:00:00 -0500"
---

# RoLT: Robot Learning with Text

> Nguồn: https://arxiv.org/abs/2612.30082 · 📅 Mon, 21 Dec 2026 00:00:00 -0500

arXiv:2612.30082v1 Announce Type: new 
Abstract: Language models achieve impressive general intelligence leveraging universal text supervisions and large scale training. However, direct robot learning with text is still considered sub-optimal. State-of-the-art (SOTA) relies on vision language action models (VLAs) with extra architectures/losses not compatible with standard vision language model (VLM) training. This work rethinks the necessity of VLAs and proposes RoLT, a surprisingly simple and strong method for robot learning with text. We reveal two bottlenecks for text-based approaches: 1) Model task-irrelevant details with text hurts performance. 2) Consume single time-step inputs is sub-optimal. RoLT solves them by: 1) Predicting sparse Ramer-Douglas-Peucker actions. 2) Using 2 time-step visual inputs. With standard VLM training, RoLT achieves 99.1%, 88.9% and 61.0% success rates on LIBERO, RoboTwin 2.0 and RoboCasa-GR1, outperforming SOTA VLAs with similar or more training budgets. Leveraging standard LLM acceleration techniques and a simple plan-while-execute strategy, RoLT fully removes robot idle time, achieving max control rates (15-20 Hz) on all three benchmarks.
