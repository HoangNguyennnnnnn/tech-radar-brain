---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.28101
published: "Fri, 18 Dec 2026 00:00:00 -0500"
---

# The Bend Is in the Data: LiDAR Beam Elevation Errors in Six Public Datasets, Estimated from Gravity

> Nguồn: https://arxiv.org/abs/2612.28101 · 📅 Fri, 18 Dec 2026 00:00:00 -0500

arXiv:2612.28101v1 Announce Type: new 
Abstract: Public datasets are fundamental for LiDAR and LiDAR-inertial odometry research, and their sensor calibration is taken as correct. Running five open-source methods under one protocol, we find that on most datasets the trajectory of every method bends against gravity: its tilt grows linearly with distance, a bowl or dome of a few tenths of a degree per 100 m whose sign follows the LiDAR unit, not the method. The published point clouds behave as if every beam elevation were off by a constant of the unit, 0.075 to 0.24 deg, which makes flat ground look like a shallow cone. We propose a method that measures the bend against the datasets' own accelerometers, without a ground-truth trajectory, and estimate each LiDAR unit's correction as the elevation offset that cancels it. The five methods, with a wide range of sensitivities to the offset, cancel the bend within 0.02 deg of their median (except one method on two units), and held-out sequences confirm the corrections within 0.02 deg on six of seven units. On KITTI's raw recordings, five methods null at 0.185 to 0.203 deg and held-out sequences at 0.200, while earlier work applies corrections of 0.205 to 0.22 deg. On held-out sequences with a level reference, the correction reduces the bend on 116 of 118 method-sequence pairs, lowers the absolute position error by more than 3% on 90 of 119 (raising it on 9), and halves the vertical error. We release the corrections and an open-source tool that writes corrected recordings.
