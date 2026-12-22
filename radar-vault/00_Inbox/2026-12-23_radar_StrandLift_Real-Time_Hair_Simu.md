---
type: rss-capture
created: 2026-12-23
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.31944
published: "Tue, 22 Dec 2026 00:00:00 -0500"
---

# StrandLift: Real-Time Hair Simulation with Sparse Neural Prediction and Contact Correction

> Nguồn: https://arxiv.org/abs/2612.31944 · 📅 Tue, 22 Dec 2026 00:00:00 -0500

arXiv:2612.31944v1 Announce Type: new 
Abstract: A hair simulator can predict motion at a few sites along each strand, but the curve reconstructed between sites can pass through the body. We study where to correct these contacts in StrandLift, a recurrent model with 18,608 parameters that predicts displacement residuals at eight sites on each of 120,000 strands. On four development clips, one correction of the reconstructed output reduced the count of point samples more than 2 mm inside the body from 589,063 to 22,115. Correcting all 23 movable points during simulation left 1,529 such samples but reduced throughput from 1,091 to 619 updates/s. On two rapid motions applied to two characters, adding a facial contact surface to both the eight-site update and the output reduced crossings deeper than 4 mm in a head-relative front region from 116,443 to zero. A separate rotation-dependent adjustment reduced mean position error against a rod simulation from 30.69 to 26.71 mm. Combining the changes gave two such crossings and 26.80 mm error at 1,252 updates/s on an RTX 4090, including dense GPU output. Most of the improvement on high-acceleration frames occurred during running. Total hair travel fell from 87.0% to 83.3% of reference travel.
