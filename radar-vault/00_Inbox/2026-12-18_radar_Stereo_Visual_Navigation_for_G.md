---
type: rss-capture
created: 2026-12-18
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://arxiv.org/abs/2612.25559
published: "Thu, 17 Dec 2026 00:00:00 -0500"
---

# Stereo Visual Navigation for Global Displacement Prediction of Autonomous Vehicles in GNSS-Compromised Environments

> Nguồn: https://arxiv.org/abs/2612.25559 · 📅 Thu, 17 Dec 2026 00:00:00 -0500

arXiv:2612.25559v1 Announce Type: new 
Abstract: Reliable vehicle localization remains challenging in Global Navigation Satellite System (GNSS)-compromised and GNSS-denied environments where satellite positioning may become unavailable, degraded, or vulnerable to interference and spoofing. This paper presents a stereo visual navigation framework for short-horizon planar global displacement prediction of autonomous vehicles. Stereo point correspondences are established using the Scale Invariant Feature Transform (SIFT), and temporal correspondences are tracked using a chained Kanade--Lucas--Tomasi (KLT) tracker. The resulting correspondences form a compact 101 geometric feature representation. A conditional framework classifies displacement direction independently for the global longitudinal and lateral displacement components ($dx_g$ and $dy_g$, respectively) using XGBoost classifiers, followed by specialized XGBoost prediction models. Evaluation uses a custom differential-drive vehicle equipped with a synchronized 60 mm baseline global-shutter stereo camera system in an indoor miniature city environment with VICON motion capturing ground truth. The proposed classifiers achieved test accuracies of 88.5\% and 88.0\% for $dx_g$ and $dy_g$, respectively. The displacement prediction framework achieved three-standard-deviation displacement error of 19.54 mm and 19.86 mm for $dx_g$ and $dy_g$. At the trajectory level, the reconstructed visual trajectory achieved an ATE RMSE of 210.92 mm and a translational RPE RMSE of 7.12 mm. The complete framework required approximately 216.8 ms per displacement estimate, corresponding to 4.6 updates per second. These results demonstrate the effectiveness of compact geometric features for short-horizon planar displacement prediction in GNSS-compromised and GNSS-denied environments.
