---
type: rss-capture
created: 2026-12-15
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.18174
published: "Mon, 14 Dec 2026 00:00:00 -0500"
---

# ZETA-NAV: Zero-Shot Traversability-Aware Navigation for Uncertain Off-Road Environments

> Nguồn: https://arxiv.org/abs/2612.18174 · 📅 Mon, 14 Dec 2026 00:00:00 -0500

arXiv:2612.18174v1 Announce Type: new 
Abstract: Reliable traversability estimation is challenging in off-road environments due to varying terrain conditions and previously unseen obstacles appearing during navigation. This paper presents ZETA-NAV, a zero-shot traversability-aware navigation framework that combines a vision-language model (VLM) with open-vocabulary semantic segmentation to estimate terrain traversability without domain-specific training. The VLM identifies terrain categories and traversability priors, which are localized using open-vocabulary segmentation and combined with LiDAR observations to build navigation costmaps. An uncertainty-driven feedback mechanism monitors the planned path and re-queries the VLM when uncertain regions are detected. The terrain vocabulary is updated with newly identified categories during navigation. ZETA-NAV is evaluated against five baselines in six off-road simulation environments with 150 trials per method. It achieves 100\% success, zero collisions and 0.95 VLM re-queries per run, reducing VLM re-queries by 90.2\% compared to fixed-interval querying. Ablation results show that segmentation quality, consistency of VLM predictions, and retention of previous terrain priors all affect navigation performance. Real-world experiments further demonstrate collision-free navigation using onboard RGB camera and LiDAR sensors.
