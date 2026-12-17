---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.23701
published: "Wed, 16 Dec 2026 00:00:00 -0500"
---

# $\Sigma_0$: From Human Interaction and Motion to Humanoid Loco-Manipulation

> Nguồn: https://arxiv.org/abs/2612.23701 · 📅 Wed, 16 Dec 2026 00:00:00 -0500

arXiv:2612.23701v1 Announce Type: new 
Abstract: Humanoid loco-manipulation requires a robot to preserve a hand-object interaction while adapting its whole-body motion across varying initial states. Collecting synchronized whole-body teleoperation demonstrations is costly, yet egocentric videos offer scalable supervision at different action granularities: fine-grained wrist and fingertip trajectories capture object interaction, whereas sparse skeletal motion describes whole-body coordination. This supervision-execution asymmetry motivates learning the two priors separately and coupling them during robot control. We present $\Sigma_0$, a vision-language-action framework that learns an interaction prior through hand-action prediction and a coordination prior by jointly reconstructing observed skeletal motion and forecasting its future evolution. During robot-supervised post-training, the policy integrates both priors through proprioception-conditioned serial cross-attention, directly predicting robot-native body and hand actions without retargeting human pretraining trajectories. Across six SIMPLE tasks, $\Sigma_0$ achieves 92.8% success, surpassing the strongest baseline by 8.1 percentage points. With matched UnifoLM robot post-training, $\Sigma_0$ achieves 83.3% success using 10 task-specific demonstrations per task, versus 75.0% for the variant without human-prior pretraining using 100. These results support data-efficient humanoid control from complementary human priors.
